"""BCC, exports manuels (ADR 0027 ; guide docs/06-guides/export-mensuel-bcc.md).

L'ETL ne contacte jamais bcc.cd : il lit les dossiers déposés par le porteur dans data/cache/bcc/AAAA-MM-JJ/,
chacun avec un export.yml qui liste ses fichiers. Tous les exports sont lus dans l'ordre chronologique et, pour une
même date d'observation, la valeur de l'export le plus récent l'emporte (les exports mensuels couvrent un an et
reprennent les révisions de la BCC).

Format constaté au premier export (2026-12-29) : CSV UTF-8 avec BOM, champs entre guillemets, séparateur « , »,
point décimal, cellule vide = valeur absente ; première colonne « Date » (AAAA-MM-JJ) ou « Période » (AAAA-MM).
"""

from __future__ import annotations

import csv
import re
from dataclasses import dataclass
from pathlib import Path

import yaml

from ..cache import Cached
from ..paths import CACHE

DOSSIER = CACHE / "bcc"
SITE = "https://www.bcc.cd"
_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
COLONNES_PERIODE = ("Date", "Période")


class ExportError(ValueError):
    pass


@dataclass
class Export:
    date: str
    dossier: Path
    fichiers: dict[str, dict]


def exports(dossier: Path = DOSSIER) -> list[Export]:
    """Exports valides, du plus ancien au plus récent."""
    if not dossier.exists():
        raise ExportError(f"Aucun export de la BCC dans {dossier} (voir docs/06-guides/export-mensuel-bcc.md)")
    out = []
    for d in sorted(p for p in dossier.iterdir() if p.is_dir() and _DATE.match(p.name)):
        meta = d / "export.yml"
        if not meta.exists():
            raise ExportError(f"{d} : export.yml absent")
        m = yaml.safe_load(meta.read_text(encoding="utf-8"))
        if str(m.get("date")) != d.name:
            raise ExportError(f"{meta} : date {m.get('date')} différente du nom du dossier {d.name}")
        for nom in m.get("fichiers") or {}:
            if not (d / nom).exists():
                raise ExportError(f"{d} : fichier déclaré absent : {nom}")
        out.append(Export(d.name, d, m.get("fichiers") or {}))
    if not out:
        raise ExportError(f"Aucun dossier AAAA-MM-JJ dans {dossier}")
    return out


def lire_csv(path: Path) -> tuple[str, list[dict]]:
    with path.open(encoding="utf-8-sig", newline="") as fh:
        lignes = list(csv.DictReader(fh))
    if not lignes:
        raise ExportError(f"{path} : fichier vide")
    col = next((c for c in COLONNES_PERIODE if c in lignes[0]), None)
    if col is None:
        raise ExportError(f"{path} : colonne de période absente (attendu {COLONNES_PERIODE})")
    return col, lignes


def valeurs(fichier: str, colonnes: dict[str, str], dossier: Path = DOSSIER) -> tuple[dict, list[Cached]]:
    """{(colonne, période): (valeur brute, Cached)} fusionné sur tous les exports contenant `fichier`."""
    fusion: dict[tuple[str, str], tuple[str, Cached]] = {}
    fichiers: list[Cached] = []
    trouve = False
    for ex in exports(dossier):
        if fichier not in ex.fichiers:
            continue
        trouve = True
        path = ex.dossier / fichier
        c = Cached(path, SITE + ex.fichiers[fichier]["page"], f"{ex.date}T00:00:00Z", True)
        fichiers.append(c)
        col_p, lignes = lire_csv(path)
        manquantes = set(colonnes) - set(lignes[0])
        if manquantes:
            raise ExportError(f"{path} : colonnes absentes {sorted(manquantes)} (la BCC a-t-elle renommé une série ?)")
        for l in lignes:
            for col in colonnes:
                brut = (l[col] or "").strip()
                if brut:
                    fusion[(col, l[col_p].strip())] = (brut, c)
    if not trouve:
        raise ExportError(f"Aucun export ne contient {fichier}")
    return fusion, fichiers


def aberrants(serie: dict[str, float], fenetre: int, seuil: float) -> dict[str, float]:
    """Périodes dont la valeur s'écarte de plus de `seuil` de la médiane des `fenetre` voisins de chaque côté.
    Repère les erreurs de saisie de la source (ex. USD/CDF à 921 au lieu de 1 500 début juillet 2017 et 2018)."""
    from statistics import median
    cles = sorted(serie)
    out = {}
    for i, k in enumerate(cles):
        voisins = [serie[c] for c in cles[max(0, i - fenetre):i] + cles[i + 1:i + 1 + fenetre]]
        if voisins:
            m = median(voisins)
            if m and abs(serie[k] - m) / abs(m) > seuil:
                out[k] = m
    return out

