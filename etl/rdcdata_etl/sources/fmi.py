"""FMI, API SDMX 3.0 (portail de données du FMI, sans clé). ADR 0027.

Documentation : https://data.imf.org/en/Resource-Pages/IMF-API (SDMX 2.1 et 3.0). Point d'accès des données :
  https://api.imf.org/external/sdmx/3.0/data/dataflow/{agence}/{flux}/+/{clé}
réponse SDMX-JSON 2.0 obtenue par l'en-tête Accept ci-dessous. Une requête par (flux, clé), mise en cache
(data/cache/) : jamais de boucle sur les séries, la clé SDMX regroupe tout ce qu'un agrégat demande. Les conditions
du FMI interdisent le téléchargement en masse automatisé : l'ETL ne lance qu'une requête par flux et par
exécution, et seulement si le cache est absent ou si --refresh est demandé.

Attribution exigée sur chaque série : « Source : International Monetary Fund, {jeu}, {lien} ».
"""

from __future__ import annotations

import re

from ..cache import Cached, fetch

BASE = "https://api.imf.org/external/sdmx/3.0/data/dataflow"
ACCEPT = "application/vnd.sdmx.data+json;version=2.0.0"
PAYS = "COD"
_M = re.compile(r"^(\d{4})-M(0[1-9]|1[0-2])$")
_Q = re.compile(r"^(\d{4})-Q([1-4])$")
_A = re.compile(r"^(\d{4})$")


def periode(p: str) -> str:
    """Période SDMX du FMI → grammaire rdcdata (ADR 0004) : 2026-M01 → 2026-01 ; 2026-Q1 et 2026 inchangés."""
    if m := _M.match(p):
        return f"{m[1]}-{m[2]}"
    if _Q.match(p) or _A.match(p):
        return p
    raise ValueError(f"Période FMI non prise en charge : {p!r}")


def url(flux: str, cle: str) -> str:
    agence, nom = flux.split("/", 1)
    return f"{BASE}/{agence}/{nom}/+/{cle}"


def lire(body: dict) -> list[dict]:
    """SDMX-JSON 2.0 → lignes {dimension: code, …, "periode": …, "valeur": float | None}."""
    data = body["data"]
    structure = data["structures"][0]["dimensions"]
    dims_series = structure["series"]
    dims_obs = structure["observation"]
    if [d["id"] for d in dims_obs] != ["TIME_PERIOD"]:
        raise ValueError(f"Dimension d'observation inattendue : {[d['id'] for d in dims_obs]}")
    temps = [v["value"] if "value" in v else v["id"] for v in dims_obs[0]["values"]]
    lignes = []
    for ds in data.get("dataSets", []):
        for cle, serie in (ds.get("series") or {}).items():
            idx = [int(i) for i in cle.split(":")]
            codes = {d["id"]: d["values"][i]["id"] for d, i in zip(dims_series, idx)}
            if codes.get("COUNTRY") != PAYS:
                raise ValueError(f"Pays inattendu dans la réponse du FMI : {codes.get('COUNTRY')}")
            for t, obs in (serie.get("observations") or {}).items():
                brut = obs[0] if obs else None
                lignes.append({**codes, "periode": periode(temps[int(t)]),
                               "valeur": None if brut in (None, "", "NaN") else float(brut)})
    return lignes


def donnees(flux: str, cle: str, refresh: bool = False) -> tuple[Cached, list[dict]]:
    if not cle.startswith(PAYS + "."):
        raise ValueError(f"La clé SDMX doit commencer par {PAYS}. : {cle}")
    c = fetch(url(flux, cle), refresh=refresh, suffix=".json", accept=ACCEPT)
    return c, lire(c.json())
