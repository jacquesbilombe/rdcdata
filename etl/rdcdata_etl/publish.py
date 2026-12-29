"""Étape « publication » : millésimes, fichiers SQL par base, exports Parquet/CSV/datapackage (ADR 0007, 0022)."""

from __future__ import annotations

import csv
import json
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

from . import sql
from .build import Built
from .cache import Cached, sha256_file
from .catalog import Catalog, aggregate_rows, catalogue_rows, vocabulary_rows
from .paths import OUT, ROOT
from .series import FACTOR
from .territory import Territory
from .util import sql_lit, utc_now

OBS_COLS = ["series_id", "unit_id", "period", "period_start", "period_end", "value", "value_code",
            "published_value", "obs_status", "obs_flags", "conf_status", "lower_bound", "upper_bound",
            "release_id", "source_file_sha256", "extraction_cell_id", "comment"]
# Colonnes dont le changement fait d'une observation une « révision » archivée (ADR 0007 §2). La ligne archivée
# garde toute sa provenance. source_file_sha256 n'en fait pas partie : un nouveau téléchargement qui confirme
# la même valeur n'est pas une révision (sinon chaque mise à jour de source archiverait toutes les lignes).
REV_DIFF = ["period_start", "period_end", "value", "value_code", "published_value", "obs_status", "obs_flags",
            "conf_status", "lower_bound", "upper_bound", "extraction_cell_id", "comment"]


@dataclass
class Release:
    aggregate_id: int
    id: str
    version: str
    kind: str              # initiale | revision | reprise | inchange
    content_sha256: str
    unchanged: bool        # rien à charger
    new: bool = False      # ligne data_release à créer


def _semver(v: str) -> tuple[int, ...]:
    return tuple(int(x) for x in v.split("."))


@dataclass
class Plan:
    run_id: str
    files: dict[str, Path] = field(default_factory=dict)          # base physique → fichier SQL
    releases: list[Release] = field(default_factory=list)
    uploads: list[tuple[str, str, Path]] = field(default_factory=list)  # (bucket, clé, fichier)
    report: dict = field(default_factory=dict)


def git_state() -> str | None:
    try:
        head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
        dirty = subprocess.run(["git", "status", "--porcelain"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        return head + ("-modifie" if dirty else "")
    except (OSError, subprocess.CalledProcessError):
        return None


def next_release(agg_id: int, sha: str, releases: list[dict], loaded: str | None) -> Release:
    """Millésime à publier.

    releases : tous les millésimes de l'agrégat dans le catalogue ; loaded : millésime présent dans la base de
    données cible (aggregate_state). Un millésime de même contenu déjà enregistré est repris (exécution
    précédente interrompue, base cible recréée) ; sinon la version suit le plus grand millésime existant,
    jamais le seul millésime courant : une version publiée n'est jamais réécrite.
    """
    same = [r for r in releases if r["content_sha256"] == sha]
    if same:
        r = next((x for x in same if x["is_current"]), None) or max(same, key=lambda x: _semver(x["version"]))
        if r["is_current"] and loaded == r["id"]:
            return Release(agg_id, r["id"], r["version"], "inchange", sha, True)
        return Release(agg_id, r["id"], r["version"], "reprise", sha, False)
    if not releases:
        version, kind = "1.0.0", "initiale"
    else:
        major, minor, _ = max(_semver(r["version"]) for r in releases)
        version, kind = f"{major}.{minor + 1}.0", "revision"
    return Release(agg_id, f"{agg_id}@{version}", version, kind, sha, False, True)


def _raw_key(source_id: str, f: Cached) -> str:
    ext = Path(f.path.name).suffix or (".json" if (f.content_type or "").startswith("application/json") else "")
    return f"brut/{source_id}/{f.retrieved_at[:10]}/{f.sha256}{ext}"


def _swap(lo: int, hi: int, release_id: str, now: str) -> list[str]:
    """Bascule préparation → observation pour une plage de séries (ADR 0022 §3).

    1. Une valeur inchangée garde le millésime où elle est apparue (observation.release_id) : c'est ce qui permet
       de reconstituer un millésime passé.
    2. Les valeurs révisées ou supprimées sont archivées dans observation_revision avec toute leur provenance.
    3. Remplacement des observations de la plage.
    """
    cols = ", ".join(OBS_COLS)
    rev_cols = [c for c in OBS_COLS if c not in ("series_id", "unit_id", "period", "release_id")]
    key = "s.series_id = o.series_id AND s.unit_id = o.unit_id AND s.period = o.period"
    diff = " OR ".join(f"s.{c} IS NOT o.{c}" for c in REV_DIFF)
    same = " AND ".join(f"s.{c} IS o.{c}" for c in REV_DIFF)
    return [
        "UPDATE observation_staging AS s SET release_id = o.release_id FROM observation o\n"
        + f"WHERE {key} AND s.series_id BETWEEN {lo} AND {hi} AND {same};",
        "INSERT INTO observation_revision (series_id, unit_id, period, release_id, " + ", ".join(rev_cols)
        + ", change_kind, superseded_by, superseded_at)\n"
        + "SELECT o.series_id, o.unit_id, o.period, o.release_id, " + ", ".join(f"o.{c}" for c in rev_cols)
        + ", CASE WHEN s.series_id IS NULL THEN 'suppression' ELSE 'revision' END, "
        + f"{sql_lit(release_id)}, {sql_lit(now)}\n"
        + f"FROM observation o LEFT JOIN observation_staging s ON {key}\n"
        + f"WHERE o.series_id BETWEEN {lo} AND {hi} AND (s.series_id IS NULL OR {diff})\n"
        + "ON CONFLICT DO NOTHING;",
        f"DELETE FROM observation WHERE series_id BETWEEN {lo} AND {hi};",
        f"INSERT INTO observation ({cols}) SELECT {cols} FROM observation_staging WHERE series_id BETWEEN {lo} AND {hi};",
        f"DELETE FROM observation_staging WHERE series_id BETWEEN {lo} AND {hi};",
    ]


def export(b: Built, r: Release, cat: Catalog, out: Path = OUT,
           names: dict[str, str] | None = None) -> list[tuple[str, Path]]:
    """Parquet + CSV + datapackage.json immuables pour un millésime. Colonnes identiques au CSV de l'API
    (`/v1/aggregates/{id}/data?format=csv`), sans `first_release` : le fichier entier est un millésime."""
    a = b.aggregate
    d = out / "donnees" / "agregats" / str(a["id"]) / r.version
    d.mkdir(parents=True, exist_ok=True)
    dims = {s["series_id"]: {} for s in b.series_dimensions}
    for s in b.series_dimensions:
        dims[s["series_id"]][s["dimension_id"]] = s["category_code"]
    var_code = {v["id"]: v["code"] for v in cat["variables.yml"]["variables"]}
    svar = {s["id"]: var_code[s["variable_id"]] for s in b.series}
    order = [x["dimension"] for x in a["dimensions"]]
    names = names or {}
    rows = []
    for o in b.observations:
        row = {"variable": svar[o["series_id"]], "series": o["series_id"]}
        row |= {k: dims.get(o["series_id"], {}).get(k) for k in order}
        row |= {"unit": o["unit_id"], "unit_name": names.get(o["unit_id"]), "period": o["period"],
                "value": o["value"], "value_code": o["value_code"], "published_value": o["published_value"],
                "status": o["obs_status"], "flags": o["obs_flags"], "lower_bound": o["lower_bound"],
                "upper_bound": o["upper_bound"]}
        rows.append(row)
    pq.write_table(pa.Table.from_pylist(rows), d / "observations.parquet")
    with (d / "observations.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    lic = {x["id"]: x for x in cat["licences.yml"]["licences"]}
    srcs = {x["id"]: x for x in cat["sources.yml"]["sources"]}
    used = [srcs[s["id"]] for s in a["sources"]]
    types = {"series": "integer", "value": "number", "lower_bound": "number", "upper_bound": "number"}
    package = {
        "name": a["code"], "title": a["titre"], "version": r.version, "id": f"https://rdcdata.org/agregats/{a['id']}",
        "licenses": [{"name": s["licence"], "path": lic[s["licence"]].get("url"), "title": lic[s["licence"]]["nom"]} for s in used],
        "sources": [{"title": s["citation"], "path": s["url"]} for s in used],
        "contributors": [{"title": "rdcdata.org", "role": "processor"}],
        "resources": [{"name": "observations", "path": "observations.csv", "format": "csv", "mediatype": "text/csv",
                       "encoding": "utf-8", "schema": {"fields": [{"name": k, "type": types.get(k, "string")} for k in rows[0]]}}],
    }
    (d / "datapackage.json").write_text(json.dumps(package, ensure_ascii=False, indent=2), encoding="utf-8")
    base = f"agregats/{a['id']}/{r.version}"
    return [(f"{base}/{n}", d / n) for n in ("observations.parquet", "observations.csv", "datapackage.json")]


def run_row(run_id: str, triggered_by: str = "manuel") -> dict:
    lock = ROOT / "etl" / "uv.lock"
    return {"id": run_id, "pipeline": "rdcdata-etl", "started_at": utc_now(), "ended_at": None,
            "status": "en_cours", "git_commit": git_state(),
            "lockfile_sha256": sha256_file(lock) if lock.exists() else None,
            "container_image": None, "params_json": None, "triggered_by": triggered_by}


def plan(cat: Catalog, territory: Territory, built: list[Built], releases: dict[int, list[dict]],
         loaded: dict[int, str], *, run_id: str, out: Path = OUT) -> Plan:
    """Prépare les fichiers SQL et les objets R2, dans l'ordre d'exécution (ADR 0022) :

    1. catalogue.sql : métadonnées, territoire, provenance ; nouveaux millésimes enregistrés NON courants ;
    2. <base>.sql : séries, préparation et bascule des observations, aggregate_state ;
    3. objets R2 (exports du millésime, fichiers bruts) ;
    4. finalisation.sql : les millésimes deviennent courants. Un échec avant cette étape laisse le millésime
       précédent courant ; l'exécution suivante reprend le millésime enregistré (même contenu).
    """
    p = Plan(run_id)
    now = utc_now()
    sqldir = out / "sql"
    sqldir.mkdir(parents=True, exist_ok=True)
    physical = cat.databases["logiques"]

    files: dict[str, tuple[str, Cached]] = {}
    for b in built:
        for source_id, f in b.files:
            files.setdefault(f.sha256, (source_id, f))

    stmts: list[str] = []
    for table, rows in catalogue_rows(cat):
        stmts += sql.upsert(table, rows)
    stmts += territory.statements()
    for table, rows in aggregate_rows(cat):
        stmts += sql.upsert(table, rows)
    stmts += sql.upsert("source_file", [
        {"sha256": sha, "source_id": sid, "url": f.url, "r2_key": _raw_key(sid, f), "bytes": f.path.stat().st_size,
         "media_type": f.content_type, "retrieved_at": f.retrieved_at, "http_last_modified": f.last_modified,
         "http_etag": f.etag} for sha, (sid, f) in files.items()])
    stmts += sql.upsert("etl_run_input", [{"run_id": run_id, "source_file_sha256": sha} for sha in files])

    stats: dict[str, list[str]] = {}
    final: list[str] = []
    for b in built:
        a = b.aggregate
        r = next_release(a["id"], b.content_sha256, releases.get(a["id"], []), loaded.get(a["id"]))
        p.releases.append(r)
        p.report[a["id"]] = {"millesime": r.id, "type": r.kind, "series": len(b.series),
                             "observations": len(b.observations), "controles": b.messages}
        if r.unchanged:
            continue
        if r.new:  # INSERT simple : échoue plutôt que de réécrire un millésime existant
            stmts += sql.insert("data_release", [{
                "id": r.id, "aggregate_id": a["id"], "version": r.version, "released_at": now, "kind": r.kind,
                "notes": None, "run_id": run_id, "r2_parquet_key": f"agregats/{a['id']}/{r.version}/observations.parquet",
                "content_sha256": r.content_sha256, "doi": None, "is_current": 0}])
        final.append(f"UPDATE data_release SET is_current = (id = {sql_lit(r.id)}) WHERE aggregate_id = {a['id']};")
        db = physical[a["base"]]
        lo, hi = a["id"] * FACTOR, a["id"] * FACTOR + FACTOR - 1
        s = stats.setdefault(db, [])
        s += sql.upsert("series", b.series)
        s += sql.upsert("series_dimension", b.series_dimensions)
        s.append(f"DELETE FROM observation_staging WHERE series_id BETWEEN {lo} AND {hi};")
        s += sql.insert("observation_staging", [{**o, "release_id": r.id} for o in b.observations])
        s += _swap(lo, hi, r.id, now)
        s += sql.upsert("aggregate_state", [{"aggregate_id": a["id"], "release_id": r.id, "loaded_at": now}])
        for key, path in export(b, r, cat, out, {u["id"]: u["name"] for u in territory.units}):
            p.uploads.append(("rdcdata-donnees", key, path))

    for sha, (sid, f) in files.items():
        p.uploads.append(("rdcdata-brut", _raw_key(sid, f), f.path))

    def write(name: str, statements: list[str], comment: str) -> None:
        path = sqldir / f"{name}.sql"
        path.write_text(sql.script(statements, comment), encoding="utf-8")
        p.files[name] = path

    write("catalogue", stmts, f"rdcdata-etl {run_id} : catalogue")
    voc = [s for t, rows in vocabulary_rows(cat, "connaissance") for s in sql.upsert(t, rows)]
    write("connaissance", voc, f"rdcdata-etl {run_id} : vocabulaires de la connaissance")
    for db, s in stats.items():
        s += sql.upsert("load_state", [{"id": 1, "version": run_id, "loaded_at": now}])
        write(db, s, f"rdcdata-etl {run_id} : observations ({db})")
    write("finalisation", final, f"rdcdata-etl {run_id} : millésimes courants")
    return p
