"""Chemins du dépôt."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CATALOG = ROOT / "catalog"
DB = ROOT / "db"
MIGRATIONS = DB / "migrations"
DATA = ROOT / "data"
CACHE = DATA / "cache"
OUT = DATA / "out"
