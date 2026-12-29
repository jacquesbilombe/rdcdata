"""rdcdata-etl : catalogue YAML + sources ouvertes → D1/R2 LOCAUX.

    uv run --project etl rdcdata-etl catalogue        # valide le catalogue (JSON Schema + références)
    uv run --project etl rdcdata-etl executer         # pipeline complet ; lit le cache, ne télécharge que le manquant
    uv run --project etl rdcdata-etl executer --dry-run   # génère SQL et exports sans appeler wrangler
    uv run --project etl rdcdata-etl executer --registre  # autorise l'ajout d'unités et de séries aux registres
"""

from __future__ import annotations

import argparse
import json
import secrets
import sys
import time

from . import build, catalog, load, publish, sql
from .paths import CATALOG, OUT
from .sources import hdx
from .territory import build as build_territory


def cmd_catalogue(_args) -> int:
    cat = catalog.load()
    errs = catalog.validate(cat)
    for e in errs:
        print("✗ " + e)
    if errs:
        print(f"{len(errs)} erreur(s) dans {CATALOG}")
        return 1
    themes = cat.theme_ids()
    print(f"✓ catalogue valide : {len(themes)} nœuds de taxonomie, {len(cat.aggregates)} agrégats, "
          f"{len(cat['couverture.yml']['demandes'])} domaines demandés couverts")
    return 0


def _state(prefix: str, physical: list[str]) -> tuple[dict[int, list[dict]], dict[int, str]]:
    """Millésimes du catalogue et millésime chargé dans chaque base cible (lecture seule, D1 locales)."""
    releases: dict[int, list[dict]] = {}
    for r in load.query(prefix + "catalogue",
                        "SELECT aggregate_id, id, version, content_sha256, is_current FROM data_release"):
        releases.setdefault(r["aggregate_id"], []).append(r)
    loaded: dict[int, str] = {}
    for db in physical:
        for r in load.query(prefix + db, "SELECT aggregate_id, release_id FROM aggregate_state"):
            loaded[r["aggregate_id"]] = r["release_id"]
    return releases, loaded


def cmd_executer(args) -> int:
    run_id = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime()) + "-" + secrets.token_hex(2)
    print(f"Exécution {run_id}" + (" (dry-run : rien n'est écrit dans D1, R2 ni les registres)" if args.dry_run else ""))
    print("1/5 Catalogue")
    cat = catalog.load()
    errs = catalog.validate(cat)
    if errs:
        for e in errs:
            print("✗ " + e)
        return 1
    actifs = [d for d in cat.databases["physiques"] if d["active"]]
    prefix = cat.databases["prefixe"]
    stats_dbs = sorted(set(cat.databases["logiques"].values()))

    print("2/5 Référentiel territorial (COD-AB)")
    _, xlsx, meta = hdx.resource("cod-ab-cod", "cod_admin_boundaries.xlsx", args.refresh)
    territory = build_territory(xlsx.path, source_id="hdx.cod-ab-cod",
                                update_registry=args.registre and not args.dry_run)
    print(f"  {len(territory.units)} unités, {len(territory.codes)} codes"
          + (f", {len(territory.new_ids)} nouvelles au registre" if territory.new_ids else ""))

    print("3/5 Sources et contrôles")
    builder = build.Builder(cat, territory, refresh=args.refresh, new_series=args.registre,
                            save_registry=not args.dry_run)
    built = []
    for a in sorted(cat.aggregates, key=lambda x: x["id"]):
        b = builder.build(a)
        if a["id"] == min(x["id"] for x in cat.aggregates):
            b.files += [("hdx.cod-ab-cod", xlsx), ("hdx.cod-ab-cod", meta)]
        built.append(b)
        print(f"  {a['id']} {a['code']} : {len(b.observations)} observations" +
              "".join(f"\n    · {m}" for m in b.messages))

    print("4/5 Publication" + (" (dry-run)" if args.dry_run else " dans D1/R2 locaux"))
    if not args.dry_run:
        for d in actifs:
            load.migrate(prefix + d["nom"])
    try:
        releases, loaded = _state(prefix, stats_dbs)
    except load.WranglerError:
        if not args.dry_run:
            raise
        releases, loaded = {}, {}
        print("  bases locales absentes ou non migrées : millésimes estimés comme initiaux")
    out = OUT / "dry-run" if args.dry_run else OUT
    p = publish.plan(cat, territory, built, releases, loaded, run_id=run_id, out=out)

    if not args.dry_run:
        cat_db = prefix + "catalogue"
        # L'exécution est enregistrée avant tout chargement : un échec laisse toujours une trace.
        load.wrangler("d1", "execute", cat_db, "--local", "--command",
                      sql.upsert("etl_run", [publish.run_row(run_id)])[0])
        status = "echec"
        try:
            load.execute_file(cat_db, p.files["catalogue"])
            for name, path in p.files.items():
                if name not in ("catalogue", "finalisation"):
                    load.execute_file(prefix + name, path)
            for bucket, key, path in p.uploads:
                load.r2_put(bucket, key, path)
            load.execute_file(cat_db, p.files["finalisation"])  # les millésimes deviennent courants en dernier
            status = "succes"
        finally:
            try:
                load.wrangler("d1", "execute", cat_db, "--local", "--command",
                              f"UPDATE etl_run SET status = '{status}', "
                              f"ended_at = strftime('%Y-%m-%dT%H:%M:%SZ','now') WHERE id = '{run_id}'")
            except load.WranglerError as e:  # ne pas masquer l'erreur d'origine
                print(f"  ⚠ statut de l'exécution non enregistré : {e}")

    print("5/5 Résumé")
    print(json.dumps({"execution": run_id, "fichiers_sql": {k: str(v) for k, v in p.files.items()},
                      "agregats": p.report, "objets_r2": len(p.uploads)}, indent=2, ensure_ascii=False))
    return 0


def cmd_fixtures(_args) -> int:
    from . import fixtures

    fixtures.write()
    return 0


def main() -> None:
    ap = argparse.ArgumentParser(prog="rdcdata-etl")
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("catalogue", help="valider le catalogue")
    sub.add_parser("fixtures-api", help="régénérer le jeu de données des tests de l'API")
    ex = sub.add_parser("executer", help="exécuter le pipeline")
    ex.add_argument("--refresh", action="store_true", help="ignorer le cache et retélécharger")
    ex.add_argument("--dry-run", action="store_true", help="ne pas appeler wrangler")
    ex.add_argument("--registre", action="store_true",
                    help="autoriser l'ajout d'unités territoriales et de séries aux registres (à relire dans git)")
    args = ap.parse_args()
    if args.cmd == "catalogue":
        sys.exit(cmd_catalogue(args))
    if args.cmd == "fixtures-api":
        sys.exit(cmd_fixtures(args))
    if args.cmd in (None, "executer"):
        if args.cmd is None:
            args = ex.parse_args([])
        sys.exit(cmd_executer(args))


if __name__ == "__main__":
    main()
