"""Registre des séries (ADR 0004) : identifiants globaux et stables.

id = aggregate_id × 10 000 000 + n. Le registre `catalog/registre/series/<agrégat>.csv` est versionné dans git :
une série garde son identifiant dans tous les environnements et après une scission de base. Ajout seul.
"""

from __future__ import annotations

import csv

from .paths import CATALOG

DIR = CATALOG / "registre" / "series"
FACTOR = 10_000_000


def series_key(categories: dict[str, str], order: list[str]) -> str:
    """Clé canonique : dimensions dans l'ordre de position, « DIM=code » séparés par « | »."""
    return "|".join(f"{d}={categories[d]}" for d in order)


class RegistryError(ValueError):
    pass


class Registry:
    """allow_new=False : une série inconnue arrête l'exécution (relancer avec --registre, puis relire le CSV)."""

    def __init__(self, aggregate_id: int, *, allow_new: bool = True):
        self.aggregate_id = aggregate_id
        self.allow_new = allow_new
        self.path = DIR / f"{aggregate_id}.csv"
        self.rows: dict[tuple[int, str], int] = {}
        if self.path.exists():
            with self.path.open(encoding="utf-8", newline="") as fh:
                for r in csv.DictReader(fh):
                    k, sid = (int(r["variable_id"]), r["series_key"]), int(r["id"])
                    if k in self.rows:
                        raise RegistryError(f"{self.path.name} : série {k} en double")
                    if sid in self.rows.values():
                        raise RegistryError(f"{self.path.name} : identifiant {sid} attribué deux fois (fusion git ?)")
                    if sid // FACTOR != aggregate_id:
                        raise RegistryError(f"{self.path.name} : identifiant {sid} hors de l'agrégat {aggregate_id}")
                    self.rows[k] = sid
        self.added = 0

    def get(self, variable_id: int, key: str) -> int:
        k = (variable_id, key)
        if k not in self.rows:
            if not self.allow_new:
                raise RegistryError(f"Agrégat {self.aggregate_id} : série nouvelle {k} ; relancer avec --registre")
            n = max((i % FACTOR for i in self.rows.values()), default=0) + 1
            if n >= FACTOR:
                raise OverflowError(f"Agrégat {self.aggregate_id} : plus de séries disponibles")
            self.rows[k] = self.aggregate_id * FACTOR + n
            self.added += 1
        return self.rows[k]

    def save(self) -> None:
        if not self.added:
            return
        DIR.mkdir(parents=True, exist_ok=True)
        with self.path.open("w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(["id", "variable_id", "series_key"])
            for (var, key), sid in sorted(self.rows.items(), key=lambda x: x[1]):
                w.writerow([sid, var, key])
