"""Référentiel territorial depuis la COD-AB (ADR 0005).

Les identifiants internes (`cd.prov.kinshasa`, `cd.zs.barumbu`…) sont attribués UNE fois puis conservés dans
le registre versionné `catalog/territoire/unites-codab.csv`. À chaque exécution, une unité de la COD-AB est
retrouvée par son P-code actuel ; si le P-code est connu mais que le nom a changé, l'ETL s'arrête (un code
réattribué ne doit jamais être rattaché en silence à une autre unité).

Systèmes de codes enregistrés :
- `pcode_codab_2026` : P-code de la COD-AB (format `COD.001.002`), clé du registre ;
- `pcode_grid3` : code GRID3 / ministère de la Santé tel que livré dans la COD-AB 2026 (`adm*_srcid`, `CD7201`),
  valable depuis cette édition ;
- `pcode_v01` : P-code de la COD-AB v01, seulement pour le pays et les provinces, inchangés entre les deux éditions.
  Aux niveaux inférieurs, des codes ont été réattribués (six zones de santé, Kolwezi créé, zones déplacées : voir
  les avertissements du jeu de données) : un code v01 y désignerait parfois une autre unité. Ils ne seront
  enregistrés qu'avec la table de correspondance v01 → 2026, quand un agrégat en aura besoin.
"""

from __future__ import annotations

import csv
from dataclasses import dataclass, field
from pathlib import Path

import openpyxl

from . import sql
from .paths import CATALOG
from .util import slugify, sql_lit

REGISTRY = CATALOG / "territoire" / "unites-codab.csv"
FIELDS = ["id", "kind", "name", "pcode_codab_2026", "pcode_grid3"]
V01_MAX_LEVEL = 1  # pcode_v01 enregistré jusqu'aux provinces seulement (voir plus haut)
EXPECTED = {0: 1, 1: 26}

# niveau COD-AB → (type d'unité, niveau territorial, découpage)
LEVELS = {
    0: ("pays", "ADM0", "adm-2015"),
    1: ("province", "ADM1", "adm-2015"),
    2: ("entite_adm2", "ADM2", "adm-2015"),
    3: ("zone_sante", "ZS", "sante-codab-2026"),
    4: ("aire_sante", "AS", "sante-codab-2026"),
}
PREFIX = {"province": "prov", "entite_adm2": "adm2", "zone_sante": "zs", "aire_sante": "as"}


class TerritoryError(ValueError):
    pass


@dataclass
class Territory:
    units: list[dict] = field(default_factory=list)
    codes: list[dict] = field(default_factory=list)
    names: list[dict] = field(default_factory=list)
    memberships: list[dict] = field(default_factory=list)
    by_code: dict[tuple[str, str], str] = field(default_factory=dict)  # (système, code) → unit_id
    new_ids: list[str] = field(default_factory=list)

    def resolve(self, system: str, code: str) -> str:
        try:
            return self.by_code[(system, code)]
        except KeyError:
            raise TerritoryError(f"Code {system}:{code} inconnu du référentiel") from None

    def level_units(self, level: str, division: str) -> set[str]:
        return {m["unit_id"] for m in self.memberships if m["level_id"] == level and m["division_id"] == division}

    def statements(self) -> list[str]:
        """SQL du référentiel. Seules les colonnes fournies par la COD-AB sont réécrites : le chef-lieu, la
        géométrie publiée, les dates de validité et les notes, remplis par d'autres étapes, sont conservés."""
        out = sql.upsert("unit", self.units, update=list(UNIT_FROM_CODAB))
        out += sql.upsert("unit_code", self.codes)
        # Une nouvelle version de la COD-AB (valid_from différent) ferme la ligne précédente du même P-code,
        # pour que /v1/territories/resolve ne renvoie qu'une ligne courante.
        for d in sorted({c["valid_from"] for c in self.codes if c["system"] == "pcode_codab_2026" and c["valid_from"]}):
            out.append(
                f"UPDATE unit_code SET valid_to = {sql_lit(d)} WHERE system = 'pcode_codab_2026' AND valid_to IS NULL "
                f"AND valid_from < {sql_lit(d)} AND code IN (SELECT code FROM unit_code "
                f"WHERE system = 'pcode_codab_2026' AND valid_from = {sql_lit(d)});")
        out += sql.upsert("unit_name", self.names)
        out += sql.upsert("unit_membership", self.memberships)
        return out


UNIT_FROM_CODAB = ("kind", "name", "status", "geometry_type", "area_km2", "area_source", "geom_quality")


def read_registry(path: Path = REGISTRY) -> list[dict]:
    """Lit le registre et refuse les doublons (identifiant ou P-code), par exemple après une fusion git."""
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    for col in ("id", "pcode_codab_2026"):
        seen: set[str] = set()
        for r in rows:
            if r[col] in seen:
                raise TerritoryError(f"Registre {path.name} : {col} en double « {r[col]} »")
            seen.add(r[col])
    return rows


def write_registry(rows: list[dict], path: Path = REGISTRY) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    order = {k: i for i, k in enumerate(["pays", "province", "entite_adm2", "zone_sante", "aire_sante"])}
    rows = sorted(rows, key=lambda r: (order.get(r["kind"], 99), r["pcode_codab_2026"]))
    with path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def _sheet(wb, level: int) -> list[dict]:
    rows = wb[f"cod_admin{level}"].iter_rows(values_only=True)
    header = list(next(rows))
    return [dict(zip(header, r)) for r in rows if r and r[0]]


def build(xlsx: Path, *, source_id: str, update_registry: bool) -> Territory:
    """Construit les unités, codes, noms et appartenances depuis le classeur COD-AB."""
    wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)
    sheets = {lvl: _sheet(wb, lvl) for lvl in LEVELS}
    for lvl, n in EXPECTED.items():
        if len(sheets[lvl]) != n:
            raise TerritoryError(f"COD-AB niveau {lvl} : {n} unités attendues, {len(sheets[lvl])} trouvées")

    registry = read_registry()
    by_pcode = {r["pcode_codab_2026"]: r for r in registry}
    used = {r["id"] for r in registry}
    t = Territory()
    pcode_to_id: dict[str, str] = {}

    for lvl, (kind, level_id, division) in LEVELS.items():
        for r in sheets[lvl]:
            pcode, raw_name = r[f"adm{lvl}_pcode"], r[f"adm{lvl}_name"]
            if not pcode or raw_name is None or not str(raw_name).strip():
                raise TerritoryError(f"COD-AB niveau {lvl} : ligne sans P-code ou sans nom ({pcode!r})")
            name = str(raw_name).strip()
            src = r.get(f"adm{lvl}_srcid")
            grid3 = str(src) if (lvl > 0 and src) else None
            v01 = "CD" if lvl == 0 else (grid3 if lvl <= V01_MAX_LEVEL else None)
            if lvl == 0:
                name = "République démocratique du Congo"  # la COD-AB donne le nom anglais au niveau 0
            reg = by_pcode.get(pcode)
            if reg:
                if reg["kind"] != kind or (lvl > 0 and reg["name"] != name):
                    raise TerritoryError(
                        f"P-code {pcode} : registre « {reg['name']} » ({reg['kind']}) ≠ COD-AB « {name} » ({kind}). "
                        "Code réattribué ou renommé : décider à la main (renommage, nouvelle unité, correspondance).")
                uid = reg["id"]
            else:
                if not update_registry:
                    raise TerritoryError(f"Unité nouvelle {pcode} « {name} » : relancer avec --registre pour l'enregistrer")
                base = "cd" if lvl == 0 else f"cd.{PREFIX[kind]}.{slugify(name)}"
                uid, n = base, 2
                while uid in used:
                    uid, n = f"{base}-{n}", n + 1
                used.add(uid)
                reg = {"id": uid, "kind": kind, "name": name, "pcode_codab_2026": pcode, "pcode_grid3": grid3 or ""}
                registry.append(reg)
                by_pcode[pcode] = reg
                t.new_ids.append(uid)
            pcode_to_id[pcode] = uid

            area = r.get("area_sqkm")
            version = f"v{r.get('version')} ({r['updated'].date().isoformat()})" if r.get("updated") else None
            valid = r["valid_from"].date().isoformat() if r.get("valid_from") else ""
            t.units.append({"id": uid, "kind": kind, "name": name, "valid_from": None, "valid_to": None,
                            "date_precision": None, "status": "operationnel" if lvl >= 3 else "officiel",
                            "seat_unit_id": None, "geometry_type": "polygone",
                            "area_km2": round(area, 2) if area else None,
                            "area_source": "COD-AB (calcul OCHA)" if area else None, "geom_r2_key": None,
                            "geom_quality": "derivee_sante", "note": None})
            t.codes.append({"unit_id": uid, "system": "pcode_codab_2026", "code": pcode, "valid_from": valid,
                            "valid_to": None, "source_id": source_id, "source_version": version})
            if grid3:
                t.codes.append({"unit_id": uid, "system": "pcode_grid3", "code": grid3, "valid_from": valid,
                                "valid_to": None, "source_id": source_id, "source_version": version})
            if v01:
                t.codes.append({"unit_id": uid, "system": "pcode_v01", "code": v01, "valid_from": "",
                                "valid_to": None, "source_id": source_id, "source_version": version})
            t.names.append({"unit_id": uid, "lang": "fr", "name": name, "name_type": "officiel", "pejorative": 0,
                            "valid_from": None, "valid_to": None, "source": source_id})
            # Appartenances : ADM pour les niveaux 0-2 ; SANTE : ZS rattachées à la province, AS à la ZS.
            if lvl <= 2:
                parent = None if lvl == 0 else pcode_to_id[r[f"adm{lvl - 1}_pcode"]]
                t.memberships.append({"unit_id": uid, "division_id": "adm-2015", "level_id": level_id, "parent_id": parent})
            if lvl in (0, 1):
                parent = None if lvl == 0 else "cd"
                t.memberships.append({"unit_id": uid, "division_id": "sante-codab-2026", "level_id": level_id,
                                      "parent_id": parent})
            if lvl == 3:
                t.memberships.append({"unit_id": uid, "division_id": "sante-codab-2026", "level_id": level_id,
                                      "parent_id": pcode_to_id[r["adm1_pcode"]]})
            if lvl == 4:
                t.memberships.append({"unit_id": uid, "division_id": "sante-codab-2026", "level_id": level_id,
                                      "parent_id": pcode_to_id[r["adm3_pcode"]]})

    # Codes internationaux du pays (ISO 3166-1, M49)
    t.codes += [{"unit_id": "cd", "system": "iso3166_1", "code": "CD", "valid_from": "", "valid_to": None,
                 "source_id": None, "source_version": None},
                {"unit_id": "cd", "system": "m49", "code": "180", "valid_from": "", "valid_to": None,
                 "source_id": None, "source_version": None}]
    for c in t.codes:
        key = (c["system"], c["code"])
        if key in t.by_code and t.by_code[key] != c["unit_id"]:
            raise TerritoryError(f"Code {key} attribué à deux unités")
        t.by_code[key] = c["unit_id"]
    if update_registry and t.new_ids:
        write_registry(registry)
    return t
