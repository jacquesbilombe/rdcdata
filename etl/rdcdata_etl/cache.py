"""Cache local des téléchargements (étape « snapshot »).

Règle du projet : appels externes minimaux. Chaque URL est téléchargée au plus une fois ; les exécutions
suivantes lisent le disque. Pour retélécharger, supprimer le fichier dans data/cache/ ou passer
refresh=True (option --refresh de la CLI). Aucune nouvelle tentative automatique.
"""

from __future__ import annotations

import hashlib
import json
import time
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlparse

import requests

from .paths import CACHE

USER_AGENT = "rdcdata-etl/0.2 (+https://rdcdata.org)"
TIMEOUT = 60


@dataclass
class Cached:
    path: Path
    url: str
    retrieved_at: str  # ISO 8601 UTC, moment du téléchargement d'origine
    from_cache: bool
    last_modified: str | None = None
    etag: str | None = None
    content_type: str | None = None

    def json(self):
        return json.loads(self.path.read_text(encoding="utf-8"))

    @property
    def sha256(self) -> str:
        return sha256_file(self.path)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _key(url: str) -> Path:
    parsed = urlparse(url)
    digest = hashlib.sha256(url.encode()).hexdigest()[:16]
    name = Path(parsed.path).name or "index"
    return CACHE / parsed.netloc / f"{digest}-{name}"


def fetch(url: str, *, refresh: bool = False, suffix: str = "", accept: str | None = None) -> Cached:
    """GET avec cache disque : une seule requête par URL. `accept` : en-tête Accept (négociation SDMX)."""
    base = _key(url)
    path = base.with_name(base.name + suffix)
    meta = path.with_name(path.name + ".meta.json")
    if path.exists() and meta.exists() and not refresh:
        m = json.loads(meta.read_text())
        return Cached(path, url, m["retrieved_at"], True, m.get("last_modified"), m.get("etag"), m.get("content_type"))

    path.parent.mkdir(parents=True, exist_ok=True)
    print(f"  ↓ GET {url}")
    headers = {"User-Agent": USER_AGENT} | ({"Accept": accept} if accept else {})
    resp = requests.get(url, headers=headers, timeout=TIMEOUT, stream=True)
    resp.raise_for_status()
    tmp = path.with_name(path.name + ".part")
    with tmp.open("wb") as fh:
        for chunk in resp.iter_content(1 << 16):
            fh.write(chunk)
    tmp.replace(path)
    retrieved_at = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    info = {
        "url": url,
        "retrieved_at": retrieved_at,
        "status": resp.status_code,
        "content_type": resp.headers.get("Content-Type"),
        "last_modified": resp.headers.get("Last-Modified"),
        "etag": resp.headers.get("ETag"),
    }
    meta.write_text(json.dumps(info, indent=2))
    return Cached(path, url, retrieved_at, False, info["last_modified"], info["etag"], info["content_type"])
