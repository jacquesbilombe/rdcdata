"""HDX (API CKAN) : COD-AB (limites et P-codes) et COD-PS (population)."""

from __future__ import annotations

import csv

from ..cache import Cached, fetch

API = "https://data.humdata.org/api/3/action/package_show?id={id}"


def package(dataset_id: str, refresh: bool = False) -> tuple[dict, Cached]:
    c = fetch(API.format(id=dataset_id), refresh=refresh, suffix=".json")
    body = c.json()
    if not body.get("success"):
        raise RuntimeError(f"HDX package_show en échec pour {dataset_id} : {body.get('error')}")
    return body["result"], c


def resource(dataset_id: str, name: str, refresh: bool = False) -> tuple[dict, Cached, Cached]:
    """Renvoie (métadonnées du paquet, fichier de la ressource, réponse package_show)."""
    pkg, meta = package(dataset_id, refresh)
    for res in pkg["resources"]:
        if res.get("name", "").lower() == name.lower():
            return pkg, fetch(res["url"], refresh=refresh), meta
    raise RuntimeError(f"Ressource {name!r} absente de {dataset_id} : {[r.get('name') for r in pkg['resources']]}")


def read_csv(path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))
