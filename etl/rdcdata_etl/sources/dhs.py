"""API des indicateurs du programme DHS (https://api.dhsprogram.com/html/api-data.cfm).

Sans clé : 1 000 lignes par page au plus (https://api.dhsprogram.com/html/api-advancedqueries.cfm). Une requête
par enquête et par niveau (`breakdown=national` ou `subnational`), tous les indicateurs du catalogue réunis ; une
réponse sur plusieurs pages est refusée plutôt que parcourue page par page. Seuls les indicateurs agrégés sont
lus, jamais de microdonnées (conditions : https://api.dhsprogram.com/html/terms.cfm ; ADR 0023, point 5).
"""

from __future__ import annotations

import json

from ..cache import Cached, fetch
from ..noms import normaliser

BASE = "https://api.dhsprogram.com/rest/dhs/data"
NIVEAUX = ("national", "subnational")

# Libellés provinciaux de l'EDS 2023-24 qui ne correspondent pas au registre : orthographe de la source ou ancien nom.
# Les autres libellés se rapprochent par le nom normalisé, une fois retirés les points de niveau (« ..Kwango ») et
# la mention « (>= 2015) ».
ALIAS = {
    "BAS CONGO": "cd.prov.kongo-central",
    "HAUT LOMANI": "cd.prov.haut-lomami",
    "LOMANI": "cd.prov.lomami",
    "TANGANYKA": "cd.prov.tanganyika",
}


class DhsError(ValueError):
    pass


def url(enquete: str, indicateurs: list[str], niveau: str) -> str:
    if niveau not in NIVEAUX:
        raise DhsError(f"Niveau DHS inconnu : {niveau}")
    if not enquete.startswith("CD"):
        raise DhsError(f"Enquête hors RDC : {enquete}")
    return f"{BASE}?surveyIds={enquete}&indicatorIds={','.join(indicateurs)}&breakdown={niveau}&perpage=1000&f=json"


def lire(body: dict, enquete: str) -> list[dict]:
    if body.get("TotalPages") != 1 or body.get("RecordsReturned") != body.get("RecordCount"):
        raise DhsError(f"Réponse DHS sur plusieurs pages ({body.get('RecordCount')} lignes) : réduire la requête")
    lignes = body.get("Data") or []
    autres = {r.get("SurveyId") for r in lignes} - {enquete}
    if autres:
        raise DhsError(f"Réponse DHS pour d'autres enquêtes : {sorted(autres)}")
    return lignes


def libelle_region(label: str) -> str:
    return normaliser(label.lstrip(".").replace("(>= 2015)", ""))


def donnees(enquete: str, indicateurs: list[str], niveau: str, refresh: bool = False) -> tuple[Cached, list[dict]]:
    c = fetch(url(enquete, indicateurs, niveau), refresh=refresh)
    return c, lire(json.loads(c.path.read_text(encoding="utf-8")), enquete)


def selection(nationales: list[dict], provinciales: list[dict], provinces: dict[str, str]) -> list[tuple]:
    """(indicateur, unité, valeur) : valeurs préférées des 26 provinces (LevelRank 1) et valeur nationale de même
    période de référence (`ByVariableLabel`) que les provinces, car le DHS préfère parfois au national une autre
    période (mortalité : 5 ans au national, 10 ans par province)."""
    out, periode_ref = [], {}
    vus = set()
    for r in provinciales:
        if r["LevelRank"] != 1 or r["IsPreferred"] != 1:
            continue
        n = libelle_region(r["CharacteristicLabel"])
        unite = ALIAS.get(n) or provinces.get(n)
        if unite is None:
            raise DhsError(f"Région DHS « {r['CharacteristicLabel']} » sans province")
        cle = (r["IndicatorId"], unite)
        if cle in vus:
            raise DhsError(f"Deux valeurs préférées pour {cle}")
        vus.add(cle)
        if periode_ref.setdefault(r["IndicatorId"], r["ByVariableLabel"]) != r["ByVariableLabel"]:
            raise DhsError(f"{r['IndicatorId']} : périodes de référence différentes selon les provinces")
        out.append((r["IndicatorId"], unite, r["Value"]))
    for ind, ref in periode_ref.items():
        nat = [r for r in nationales if r["IndicatorId"] == ind and r["ByVariableLabel"] == ref and r["IsTotal"] == 1]
        if len(nat) != 1:
            raise DhsError(f"{ind} : {len(nat)} valeur(s) nationale(s) pour la période « {ref} »")
        out.append((ind, "cd", nat[0]["Value"]))
    return out
