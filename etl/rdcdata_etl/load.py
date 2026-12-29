"""Accès aux D1 et R2 LOCAUX via wrangler. Jamais --remote (règle du projet, ADR 0014)."""

from __future__ import annotations

import json
import os
import shutil
import subprocess

from .paths import ROOT

CONTENT_TYPES = {
    ".json": "application/json", ".csv": "text/csv; charset=utf-8", ".parquet": "application/vnd.apache.parquet",
    ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", ".pdf": "application/pdf",
    ".geojson": "application/geo+json", ".sql": "application/sql",
}


class WranglerError(RuntimeError):
    pass


def _bin() -> str:
    local = ROOT / "node_modules" / ".bin" / "wrangler"
    return str(local) if local.exists() else (shutil.which("wrangler") or "wrangler")


def wrangler(*args: str) -> str:
    """Exécute wrangler contre le stockage local uniquement."""
    if any(a.startswith("--remote") for a in args) or "--local" not in args or args[:1] == ("deploy",):
        raise WranglerError("Refusé : ce pipeline ne parle qu'aux D1/R2 locaux (--local).")
    env = {**os.environ, "WRANGLER_SEND_METRICS": "false", "CI": "true"}
    print("  $ wrangler " + " ".join(a if len(a) < 120 else a[:117] + "…" for a in args))
    res = subprocess.run([_bin(), *args], cwd=ROOT, env=env, capture_output=True, text=True)
    if res.returncode != 0:
        raise WranglerError(f"wrangler en échec ({res.returncode}) :\n{res.stdout[-3000:]}\n{res.stderr[-3000:]}")
    return res.stdout


def migrate(db: str) -> None:
    wrangler("d1", "migrations", "apply", db, "--local")


def execute_file(db: str, path) -> None:
    wrangler("d1", "execute", db, "--local", "--file", str(path.relative_to(ROOT)), "--yes")


def query(db: str, sql: str) -> list[dict]:
    out = wrangler("d1", "execute", db, "--local", "--command", sql, "--json")
    body = json.loads(out[out.index("["):])
    return body[0].get("results", []) if body else []


def r2_put(bucket: str, key: str, path) -> None:
    ext = "." + key.rsplit(".", 1)[-1] if "." in key else ""
    wrangler("r2", "object", "put", f"{bucket}/{key}", "--file", str(path),
             "--content-type", CONTENT_TYPES.get(ext, "application/octet-stream"), "--local")
