"""Cache local de downloads.

Regra do projeto: chamadas externas mínimas. Cada URL é baixada no máximo uma vez;
as execuções seguintes leem do disco. Para baixar de novo, apague o arquivo em
data/cache/ ou passe refresh=True (flag --refresh na CLI).
"""

from __future__ import annotations

import hashlib
import json
import time
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlparse

import requests

ROOT = Path(__file__).resolve().parents[2]
CACHE_DIR = ROOT / "data" / "cache"
USER_AGENT = "rdcdata-etl/0.1 (+https://rdcdata.org)"
TIMEOUT = 60


@dataclass
class Cached:
    path: Path
    url: str
    retrieved_at: str  # ISO 8601 UTC, momento do download original
    from_cache: bool

    def json(self):
        return json.loads(self.path.read_text(encoding="utf-8"))


def _key(url: str) -> Path:
    parsed = urlparse(url)
    digest = hashlib.sha256(url.encode()).hexdigest()[:16]
    name = Path(parsed.path).name or "index"
    return CACHE_DIR / parsed.netloc / f"{digest}-{name}"


def fetch(url: str, *, refresh: bool = False, suffix: str = "") -> Cached:
    """GET com cache em disco. Um único request por URL, sem retentativas automáticas."""
    path = _key(url).with_name(_key(url).name + suffix)
    meta = path.with_name(path.name + ".meta.json")
    if path.exists() and meta.exists() and not refresh:
        m = json.loads(meta.read_text())
        return Cached(path, url, m["retrieved_at"], True)

    path.parent.mkdir(parents=True, exist_ok=True)
    print(f"  ↓ GET {url}")
    resp = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=TIMEOUT, stream=True)
    resp.raise_for_status()
    tmp = path.with_name(path.name + ".part")
    with tmp.open("wb") as fh:
        for chunk in resp.iter_content(1 << 16):
            fh.write(chunk)
    tmp.replace(path)
    retrieved_at = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    meta.write_text(json.dumps({
        "url": url,
        "retrieved_at": retrieved_at,
        "status": resp.status_code,
        "content_type": resp.headers.get("Content-Type"),
        "last_modified": resp.headers.get("Last-Modified"),
    }, indent=2))
    return Cached(path, url, retrieved_at, False)
