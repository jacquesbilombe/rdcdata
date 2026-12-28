"""Carga nos D1 e R2 LOCAIS via wrangler (nunca --remote)."""

from __future__ import annotations

import csv
import dataclasses
import os
import shutil
import subprocess
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

from . import config
from .cache import ROOT
from .model import Area, Bundle

OUT = ROOT / "data" / "out"
ROWS_PER_INSERT = 100  # mantém cada INSERT bem abaixo de 100 KB (limite de statement do D1)
CONTENT_TYPES = {
    ".json": "application/json",
    ".csv": "text/csv; charset=utf-8",
    ".parquet": "application/vnd.apache.parquet",
    ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    ".pdf": "application/pdf",
    ".geojson": "application/geo+json",
}


def _wrangler_bin() -> str:
    local = ROOT / "node_modules" / ".bin" / "wrangler"
    return str(local) if local.exists() else (shutil.which("wrangler") or "wrangler")


def wrangler(*args: str) -> None:
    """Roda o wrangler sempre contra o armazenamento local."""
    if "--remote" in args or "--local" not in args:
        raise RuntimeError("Recusado: este pipeline só fala com D1/R2 locais (--local).")
    env = {**os.environ, "WRANGLER_SEND_METRICS": "false", "CI": "true"}
    cmd = [_wrangler_bin(), *args]
    print("  $ wrangler " + " ".join(args))
    res = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"wrangler falhou ({res.returncode}):\n{res.stdout[-2000:]}\n{res.stderr[-2000:]}")


# --- SQL -----------------------------------------------------------------------------

def _lit(v) -> str:
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return str(int(v))
    if isinstance(v, (int, float)):
        return repr(v)
    return "'" + str(v).replace("'", "''") + "'"


def _upsert(table: str, rows: list, key: tuple[str, ...]) -> list[str]:
    if not rows:
        return []
    cols = [f.name for f in dataclasses.fields(rows[0])]
    updates = ", ".join(f"{c}=excluded.{c}" for c in cols if c not in key)
    out = []
    for i in range(0, len(rows), ROWS_PER_INSERT):
        chunk = rows[i:i + ROWS_PER_INSERT]
        values = ",\n".join("(" + ", ".join(_lit(getattr(r, c)) for c in cols) + ")" for r in chunk)
        out.append(f"INSERT INTO {table} ({', '.join(cols)}) VALUES\n{values}\n"
                   f"ON CONFLICT({', '.join(key)}) DO UPDATE SET {updates};")
    return out


def theme_sql(theme: str, geo: Bundle, data: Bundle) -> tuple[str, dict]:
    datasets = [d for d in geo.datasets] + [d for d in data.datasets if d.theme == theme]
    indicators = [i for i in data.indicators if i.theme == theme]
    ids = {i.id for i in indicators}
    obs = [o for o in data.observations if o.indicator_id in ids]
    areas: list[Area] = sorted(geo.areas, key=lambda a: (a.admin_level, a.pcode))  # pais antes dos filhos

    stmts = [f"-- gerado por rdcdata_etl; tema={theme}"]
    stmts += _upsert("datasets", datasets, ("id",))
    stmts += _upsert("areas", areas, ("pcode",))
    stmts += _upsert("indicators", indicators, ("id",))
    if ids:
        # Recarga completa das séries destes indicadores: anos removidos na fonte somem aqui também.
        stmts.append(f"DELETE FROM observations WHERE indicator_id IN ({', '.join(map(_lit, sorted(ids)))});")
    stmts += _upsert("observations", obs, ("indicator_id", "pcode", "period"))
    stats = {"datasets": len(datasets), "areas": len(areas), "indicators": len(indicators), "observations": len(obs)}
    return "\n\n".join(stmts) + "\n", stats


# --- Arquivos processados ----------------------------------------------------------------

def write_tables(theme: str, data: Bundle) -> list[tuple[str, Path]]:
    ids = {i.id for i in data.indicators if i.theme == theme}
    rows = [dataclasses.asdict(o) for o in data.observations if o.indicator_id in ids]
    if not rows:
        return []
    d = OUT / theme
    d.mkdir(parents=True, exist_ok=True)
    pq.write_table(pa.Table.from_pylist(rows), d / "observations.parquet")
    with (d / "observations.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    return [(f"processed/{theme}/observations.parquet", d / "observations.parquet"),
            (f"processed/{theme}/observations.csv", d / "observations.csv")]


# --- Orquestração -------------------------------------------------------------------------

def load_all(geo: Bundle, data: Bundle, *, dry_run: bool = False) -> dict:
    (OUT / "sql").mkdir(parents=True, exist_ok=True)
    report, uploads = {}, list(geo.raw_files) + list(data.raw_files)
    for theme, db in config.THEMES.items():
        sql, stats = theme_sql(theme, geo, data)
        path = OUT / "sql" / f"{theme}.sql"
        path.write_text(sql, encoding="utf-8")
        uploads += write_tables(theme, data)
        report[theme] = stats
        if not dry_run:
            wrangler("d1", "migrations", "apply", db, "--local")
            wrangler("d1", "execute", db, "--local", "--file", str(path.relative_to(ROOT)), "--yes")

    seen = set()
    for key, file in uploads:
        if key in seen:
            continue
        seen.add(key)
        if not dry_run:
            wrangler("r2", "object", "put", f"{config.R2_BUCKET}/{key}", "--file", str(file),
                     "--content-type", CONTENT_TYPES.get(Path(key).suffix, "application/octet-stream"),
                     "--local")
    report["r2_objects"] = sorted(seen)
    return report
