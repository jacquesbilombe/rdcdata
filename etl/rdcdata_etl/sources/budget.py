"""Ministère du Budget : états de suivi budgétaire (ESB) des charges transférées en province.

PDF natifs publiés sur https://budget.gouv.cd/execution-mensuelle/ : une ligne par province (et « Services
Centraux » depuis 2025), montants en CDF cumulés depuis le début de l'exercice, ligne « TOTAL GENERAL ».
La mise en page change d'une année à l'autre (page tournée en 2020 et 2022, colonnes « Prév. Lin. » ou « Créd.
Après Vir. », « Transfert » ou « Paiements ») : la lecture repose sur la position de chaque mot (pdfplumber), les
colonnes sont reconnues à leur en-tête et chaque montant est rangé dans la colonne dont l'en-tête est le plus proche.
Contrôle bloquant : pour chaque colonne, provinces + services centraux = TOTAL GENERAL.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

import pdfplumber

# En-têtes reconnus : premier mot (minuscules, sans accents) → colonne canonique.
ENTETES = {
    "credit": "credits_votes", "credits": "credits_votes",
    "cred.": "credits_apres_virement",
    "prev.": "prevision_lineaire", "prevision": "prevision_lineaire",
    "engagement": "engagements", "engagements": "engagements",
    "liquidation": "liquidations", "liquidations": "liquidations",
    "ordonnancement": "ordonnancements", "ordonnancements": "ordonnancements",
    "paiement": "paiements", "paiements": "paiements", "transfert": "paiements",
}
GROUPE = re.compile(r"^-?\d{1,3}$")
TITRE = re.compile(r"EX[ÉE]CUTION\s+AU\s+(\d{2})/(\d{2})/(\d{4})")
X_LIBELLE = 300      # les libellés de province sont à gauche de cette abscisse, les montants à droite
ECART_MAX = 4        # écart (pt) entre deux groupes d'un même montant : mesuré ≤ 2,5 ; entre montants ≥ 6,5
TOLERANCE_Y = 8      # écart vertical (pt) maximal entre un montant et le libellé de sa ligne


class LectureError(ValueError):
    pass


@dataclass
class Etat:
    exercice: int
    mois: int
    lignes: dict[str, dict[str, int]] = field(default_factory=dict)   # libellé → colonne → montant
    total: dict[str, int] = field(default_factory=dict)

    @property
    def periode(self) -> str:
        return f"{self.exercice}-{self.mois:02d}"


def normaliser(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^A-Z0-9]+", " ", s.upper()).strip()


def _cle(texte: str) -> str | None:
    n = normaliser(texte).lower()
    return ENTETES.get(n + "." if texte.endswith(".") else n) or ENTETES.get(n)


def _entetes(mots: list[dict]) -> dict[str, float]:
    """Colonne → abscisse du centre de son en-tête (premier mot reconnu, étendu aux mots qui le suivent)."""
    out = {}
    for i, m in enumerate(mots):
        cle = _cle(m["text"])
        if not cle or m["x0"] < X_LIBELLE or cle in out:
            continue
        fin = m["x1"]
        for n in mots[i + 1:i + 3]:   # « Crédit Voté », « Prév. Linéaire » : mots suivants sur la même ligne
            if abs(n["top"] - m["top"]) < 2 and 0 < n["x0"] - fin < 8 and not _cle(n["text"]):
                fin = n["x1"]
        out[cle] = (m["x0"] + fin) / 2
    return out


def _montants(mots: list[dict]) -> list[tuple[float, float, int]]:
    """Regroupe les groupes de chiffres voisins en montants : (centre x, centre y, valeur)."""
    groupes = sorted((m for m in mots if m["x0"] >= X_LIBELLE and GROUPE.match(m["text"])), key=lambda m: m["x0"])
    out: list[list[dict]] = []
    for g in groupes:
        # un groupe de moins de trois chiffres ne peut que commencer un montant
        suite = next((c for c in out if abs(g["top"] - c[-1]["top"]) < 2 and 0 <= g["x0"] - c[-1]["x1"] <= ECART_MAX
                      and len(g["text"].lstrip("-")) == 3), None)
        if suite is None:
            out.append([g])
        else:
            suite.append(g)
    res = []
    for c in out:
        if any(len(g["text"].lstrip("-")) != 3 for g in c[1:]):
            raise LectureError(f"Montant mal formé : {' '.join(g['text'] for g in c)}")
        res.append(((c[0]["x0"] + c[-1]["x1"]) / 2, (c[0]["top"] + c[0]["bottom"]) / 2,
                    int("".join(g["text"] for g in c))))
    return res


def _libelles(mots: list[dict]) -> list[tuple[float, str]]:
    """Lignes de libellés (centre y, texte), hors numéro d'ordre et hors en-têtes."""
    lignes: list[list[dict]] = []
    for m in sorted((m for m in mots if m["x0"] < X_LIBELLE and not m["text"].isdigit()), key=lambda m: m["top"]):
        if lignes and abs(m["top"] - lignes[-1][0]["top"]) < 3:
            lignes[-1].append(m)
        else:
            lignes.append([m])
    return [((l[0]["top"] + l[0]["bottom"]) / 2, " ".join(w["text"] for w in sorted(l, key=lambda w: w["x0"])))
            for l in lignes]


def lire(path: Path) -> Etat:
    with pdfplumber.open(path) as pdf:
        return analyser([page.extract_words(x_tolerance=1.5) for page in pdf.pages], path.name)


def analyser(pages: list[list[dict]], nom: str = "état") -> Etat:
    """`pages` : mots de chaque page (dictionnaires pdfplumber : text, x0, x1, top, bottom)."""
    etat = None
    for mots in pages:
        texte = " ".join(m["text"] for m in mots)
        t = TITRE.search(texte)
        if t and etat is None:
            etat = Etat(int(t.group(3)), int(t.group(2)))
        cols = _entetes(mots)
        if not cols:
            continue
        if etat is None:
            raise LectureError(f"{nom} : tableau avant le titre « EXÉCUTION AU jj/mm/aaaa »")
        haut_entete = max(m["top"] for m in mots if _cle(m["text"]) and m["x0"] >= X_LIBELLE)
        libelles = [(y, l) for y, l in _libelles(mots) if y > haut_entete + 4]
        for x, y, v in _montants(mots):
            if y <= haut_entete + 4:
                continue
            proches = [(abs(y - ly), l) for ly, l in libelles if abs(y - ly) <= TOLERANCE_Y]
            if not proches:
                raise LectureError(f"{nom} : montant {v} sans libellé de ligne (y={y:.0f})")
            lib = min(proches)[1]
            col = min(cols, key=lambda c: abs(cols[c] - x))
            cible = etat.total if normaliser(lib) == "TOTAL GENERAL" else etat.lignes.setdefault(lib, {})
            if col in cible:
                raise LectureError(f"{nom} : deux montants pour {lib} / {col}")
            cible[col] = v
    if etat is None:
        raise LectureError(f"{nom} : titre « EXÉCUTION AU jj/mm/aaaa » introuvable")
    if not etat.total:
        raise LectureError(f"{nom} : ligne TOTAL GENERAL introuvable")
    for col, tot in etat.total.items():
        somme = sum(l.get(col, 0) for l in etat.lignes.values())
        if abs(somme - tot) > 30:   # arrondis de la source : 5 CDF au plus constatés (2020-2026)
            raise LectureError(f"{nom} : {col}, somme des lignes {somme:,} ≠ TOTAL GENERAL {tot:,}".replace(",", " "))
    return etat
