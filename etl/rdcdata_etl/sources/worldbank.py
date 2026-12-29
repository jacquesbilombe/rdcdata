"""Banque mondiale, API v2 (World Development Indicators, source=2).

Deux appels au total pour tous les indicateurs : données + noms anglais, puis la même requête en /fr/ pour
les noms français. Une réponse déjà en cache pour le même ensemble de codes est réutilisée. Le point d'accès des métadonnées /v2/indicator/ refuse les listes séparées par « ; »
(erreur 120, testé), d'où l'usage de la réponse de données. Les codes sont triés : l'URL est stable.
"""

from __future__ import annotations

import json

from ..cache import Cached, fetch
from ..paths import CACHE

URL = ("https://api.worldbank.org/v2/{lang}country/COD/indicator/{codes}"
       "?source=2&format=json&per_page=20000")
MAX_CODES = 60  # limite documentée par appel (API Basic Call Structures)


def _cached_url(lang: str, codes: list[str]) -> str | None:
    """URL déjà en cache pour le même ensemble d'indicateurs, quel que soit l'ordre (évite une requête)."""
    prefix = f"https://api.worldbank.org/v2/{lang}country/COD/indicator/"
    for meta in (CACHE / "api.worldbank.org").glob("*.meta.json"):
        url = json.loads(meta.read_text())["url"]
        if url.startswith(prefix) and url.endswith("?" + URL.split("?", 1)[1]):
            if set(url[len(prefix):].split("?", 1)[0].split(";")) == set(codes):
                return url
    return None


def _get(lang: str, codes: list[str], refresh: bool) -> tuple[Cached, dict, list]:
    url = (None if refresh else _cached_url(lang, codes)) or URL.format(lang=lang, codes=";".join(codes))
    c = fetch(url, refresh=refresh, suffix=".json")
    body = c.json()
    if not isinstance(body, list) or len(body) < 2:
        raise RuntimeError(f"Réponse inattendue de la Banque mondiale : {str(body)[:300]}")
    header, rows = body[0], body[1] or []
    if header.get("pages", 1) != 1:
        raise RuntimeError(f"Réponse paginée ({header}) : augmenter per_page ou gérer la pagination")
    return c, header, rows


def wdi(codes: list[str], refresh: bool = False) -> dict:
    codes = sorted(set(codes))
    if len(codes) > MAX_CODES:
        raise RuntimeError(f"Plus de {MAX_CODES} indicateurs : découper les appels")
    en, header, rows = _get("", codes, refresh)
    fr, _, rows_fr = _get("fr/", codes, refresh)
    names_fr = {r["indicator"]["id"]: r["indicator"]["value"] for r in rows_fr}
    names_en, data = {}, []
    for r in rows:
        code = r["indicator"]["id"]
        names_en[code] = r["indicator"]["value"]
        if r["countryiso3code"] != "COD":
            raise RuntimeError(f"Pays inattendu dans la réponse : {r['countryiso3code']}")
        data.append({"indicator": code, "year": str(r["date"]), "value": r["value"]})
    missing = set(codes) - set(names_en)
    if missing:
        raise RuntimeError(f"Indicateurs sans réponse de la Banque mondiale : {sorted(missing)}")
    return {"files": [en, fr], "last_updated": header.get("lastupdated"), "rows": data,
            "names_en": names_en, "names_fr": names_fr}
