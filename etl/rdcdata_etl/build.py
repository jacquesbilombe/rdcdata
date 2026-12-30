"""Étape « garden » : lignes brutes des adaptateurs → observations du modèle (ADR 0004, 0009).

Le pivot est déclaratif : le bloc `extraction` du YAML de l'agrégat dit quelle colonne (ou quel indicateur)
alimente quelle variable et quelles catégories. Les contrôles du bloc `qualite` sont bloquants.
"""

from __future__ import annotations

import hashlib
import json
import math
from collections import defaultdict
from dataclasses import dataclass, field

from . import periods
from . import cache
from .cache import Cached
from .catalog import Catalog
from .series import DIR as SERIES_DIR
from .series import Registry, series_key
from .noms import normaliser
from .sources import bcc, budget, dhs, fmi, hdx, worldbank
from .territory import Territory

NULLS = {None, "", "<Null>", "NULL", "..", "-"}


class QualityError(ValueError):
    pass


@dataclass
class Built:
    aggregate: dict
    observations: list[dict] = field(default_factory=list)   # sans release_id
    series: list[dict] = field(default_factory=list)
    series_dimensions: list[dict] = field(default_factory=list)
    files: list[tuple[str, Cached]] = field(default_factory=list)  # (source_id, fichier)
    messages: list[str] = field(default_factory=list)

    @property
    def content_sha256(self) -> str:
        keys = ("series_id", "unit_id", "period", "value", "value_code", "published_value", "obs_status",
                "obs_flags", "conf_status", "lower_bound", "upper_bound")
        rows = sorted((tuple(o[k] for k in keys) for o in self.observations), key=lambda r: (r[0], r[1], r[2]))
        return hashlib.sha256(json.dumps(rows, ensure_ascii=False).encode()).hexdigest()


def _number(raw):
    if raw in NULLS:
        return None, (None if raw in (None, "") else str(raw))
    try:
        return float(str(raw).replace(" ", "").replace(" ", "")), None
    except ValueError:
        return None, str(raw)


class Builder:
    def __init__(self, cat: Catalog, territory: Territory, *, refresh: bool = False,
                 new_series: bool = False, save_registry: bool = True):
        self.cat, self.t, self.refresh = cat, territory, refresh
        self.new_series, self.save_registry = new_series, save_registry
        self.var_ids = {v["code"]: v["id"] for v in cat["variables.yml"]["variables"]}
        self._wdi = None
        self._dhs: dict[str, dict] = {}
        self._messages: dict[int, list[str]] = {}

    # -- adaptateurs ------------------------------------------------------------------
    def _rows_hdx_cod_ps(self, a: dict) -> tuple[list[tuple], list[tuple[str, Cached]]]:
        ex = a["extraction"]
        source_id = a["sources"][0]["id"]
        _, res, meta = hdx.resource(source_id.split(".", 1)[1], ex["ressource"], self.refresh)
        out = []
        for row in hdx.read_csv(res.path):
            unit = self.t.resolve(ex["territoire"]["systeme"], row[ex["territoire"]["colonne"]])
            for col, spec in ex["colonnes"].items():
                if col not in row:
                    raise QualityError(f"Agrégat {a['id']} : colonne {col} absente du fichier source")
                cats = {k: v for k, v in spec.items() if k != "variable"}
                out.append((spec["variable"], cats, unit, ex["periode"], row[col], res))
        return out, [(source_id, res), (source_id, meta)]

    def _wdi_data(self) -> dict:
        if self._wdi is None:
            codes = [c for a in self.cat.aggregates if a["extraction"]["adaptateur"] == "banque_mondiale.wdi"
                     for c in a["extraction"]["indicateurs"]]
            self._wdi = worldbank.wdi(codes, self.refresh)
        return self._wdi

    def _rows_wdi(self, a: dict) -> tuple[list[tuple], list[tuple[str, Cached]]]:
        ex, data = a["extraction"], self._wdi_data()
        unit = ex["territoire"]["unite"]
        src = a["sources"][0]["id"]
        out = [(ex["indicateurs"][r["indicator"]], {}, unit, r["year"], r["value"], data["files"][0])
               for r in data["rows"] if r["indicator"] in ex["indicateurs"] and r["value"] is not None]
        return out, [(src, f) for f in data["files"]]

    def _rows_fmi(self, a: dict) -> tuple[list[tuple], list[tuple[str, Cached]]]:
        """Une requête SDMX par entrée de `requetes` ; la série est repérée par les codes de ses dimensions hors
        COUNTRY et FREQUENCY, joints par « . » (ex. ER : « XDC_USD.PA_RT »)."""
        ex = a["extraction"]
        unit, src = ex["territoire"]["unite"], a["sources"][0]["id"]
        out, files = [], []
        for req in ex["requetes"]:
            c, lignes = fmi.donnees(req["flux"], req["cle"], self.refresh)
            files.append((req.get("source", src), c))
            vues = set()
            for r in lignes:
                code = ".".join(v for k, v in r.items() if k not in ("COUNTRY", "FREQUENCY", "periode", "valeur"))
                var = req["series"].get(code)
                if var is None or r["valeur"] is None:
                    continue
                if req.get("depuis") and periods.bounds(r["periode"])[0] < periods.bounds(req["depuis"])[0]:
                    continue
                vues.add(code)
                out.append((var, {}, unit, r["periode"], r["valeur"], c))
            absentes = set(req["series"]) - vues
            if absentes:
                raise QualityError(f"Agrégat {a['id']} : séries FMI absentes de la réponse {req['flux']} : {sorted(absentes)}")
        return out, files

    def _rows_bcc(self, a: dict) -> tuple[list[tuple], list[tuple[str, Cached]]]:
        """Exports manuels de la BCC : colonnes → variables, avec un facteur d'échelle (milliards → unités)."""
        ex = a["extraction"]
        unit, src = ex["territoire"]["unite"], a["sources"][0]["id"]
        out, files = [], []
        for nom, spec in ex["fichiers"].items():
            cols = spec["colonnes"]
            fusion, cached = bcc.valeurs(nom, cols)
            files += [(src, c) for c in cached]
            for col, cspec in cols.items():
                regle = cspec.get("aberrants")
                if not regle:
                    continue
                serie = {p: float(v) for (c_, p), (v, _) in fusion.items() if c_ == col}
                exclus = bcc.aberrants(serie, regle["fenetre"], regle["seuil"])
                for p, med in sorted(exclus.items()):
                    del fusion[(col, p)]
                if exclus:
                    self._messages.setdefault(a["id"], []).append(
                        f"{nom} « {col} » : {len(exclus)} valeur(s) aberrante(s) exclue(s) (> {regle['seuil']:.0%} de la "
                        f"médiane des voisins) : " + ", ".join(f"{p} ({serie[p]:g} ; médiane {m:g})" for p, m in sorted(exclus.items())))
            for (col, period), (brut, c) in sorted(fusion.items()):
                if spec.get("depuis") and period < spec["depuis"]:
                    continue
                facteur = cols[col].get("facteur", 1)
                value = float(brut) * facteur
                out.append((cols[col]["variable"], {}, unit, period, round(value, 6) if facteur != 1 else value, c))
        return out, files

    def _rows_budget_esb(self, a: dict) -> tuple[list[tuple], list[tuple[str, Cached]]]:
        """États de suivi budgétaire en PDF : une situation (cumul depuis janvier) par URL ; libellés → provinces."""
        ex, src = a["extraction"], a["sources"][0]["id"]
        provinces = {budget.normaliser(u["name"]): u["id"] for u in self.t.units if u["kind"] == "province"}
        provinces |= {budget.normaliser(k): v for k, v in (ex.get("alias") or {}).items()}
        hors = {budget.normaliser(x) for x in ex.get("hors_provinces") or []}
        out, files, periodes = [], [], set()
        for url in ex["etats"]:
            c = cache.fetch(url, refresh=self.refresh)
            files.append((src, c))
            try:
                e = budget.lire(c.path)
            except budget.LectureError as err:
                raise QualityError(f"Agrégat {a['id']} : {err}") from None
            if f"/esb{e.exercice}/" not in url or e.periode in periodes:
                raise QualityError(f"Agrégat {a['id']} : situation {e.periode} inattendue pour {url}")
            periodes.add(e.periode)
            vues = set()
            for lib, cols in e.lignes.items():
                n = budget.normaliser(lib)
                if n in hors:
                    continue
                if n not in provinces:
                    raise QualityError(f"Agrégat {a['id']} : {e.periode}, libellé « {lib} » sans province")
                vues.add(provinces[n])
                out += [(var, {}, provinces[n], e.periode, cols[col], c) for col, var in ex["montants"].items() if col in cols]
            if len(vues) != 26:
                raise QualityError(f"Agrégat {a['id']} : {e.periode}, {len(vues)} provinces au lieu de 26")
        return out, files

    def _dhs_data(self, enquete: str) -> dict:
        """Une requête nationale et une provinciale par enquête, avec tous les indicateurs du catalogue (triés, pour
        que l'URL, donc le cache, ne dépende pas de l'ordre des agrégats)."""
        if enquete not in self._dhs:
            ids = sorted({i for a in self.cat.aggregates if a["extraction"]["adaptateur"] == "dhs.api"
                          and a["extraction"]["enquete"] == enquete for i in a["extraction"]["indicateurs"]})
            try:
                c_nat, nat = dhs.donnees(enquete, ids, "national", self.refresh)
                c_sub, sub = dhs.donnees(enquete, ids, "subnational", self.refresh)
                provinces = {normaliser(u["name"]): u["id"] for u in self.t.units if u["kind"] == "province"}
                rows = dhs.selection(nat, sub, provinces)
            except dhs.DhsError as err:
                raise QualityError(f"DHS {enquete} : {err}") from None
            annees = {str(r["SurveyYear"]) for r in nat + sub}
            if len(annees) != 1:
                raise QualityError(f"DHS {enquete} : plusieurs années d'enquête {sorted(annees)}")
            self._dhs[enquete] = {"rows": rows, "national": c_nat, "provincial": c_sub, "annee": annees.pop()}
        return self._dhs[enquete]

    def _rows_dhs(self, a: dict) -> tuple[list[tuple], list[tuple[str, Cached]]]:
        ex, src = a["extraction"], a["sources"][0]["id"]
        d = self._dhs_data(ex["enquete"])
        out, manquants = [], []
        for ind, var in ex["indicateurs"].items():
            lignes = [(u, v) for i, u, v in d["rows"] if i == ind]
            provinces = {u for u, _ in lignes if u != "cd"}
            if "cd" not in {u for u, _ in lignes} or len(provinces) < 25:
                raise QualityError(f"Agrégat {a['id']} : {ind}, {len(provinces)} provinces (25 au moins attendues)")
            if len(provinces) < 26:
                manquants.append(f"{ind} : {26 - len(provinces)} province(s) sans valeur dans l'API")
            out += [(var, {}, u, d["annee"], v, d["national"] if u == "cd" else d["provincial"]) for u, v in lignes]
        if manquants:
            self._messages.setdefault(a["id"], []).extend(manquants)
        return out, [(src, d["national"]), (src, d["provincial"])]

    ADAPTERS = {"hdx.cod_ps": _rows_hdx_cod_ps, "banque_mondiale.wdi": _rows_wdi, "fmi.sdmx": _rows_fmi,
                "bcc.export_manuel": _rows_bcc, "budget.esb_transferts": _rows_budget_esb,
                "dhs.api": _rows_dhs}

    # -- construction -----------------------------------------------------------------
    def build(self, a: dict) -> Built:
        adapter = self.ADAPTERS.get(a["extraction"]["adaptateur"])
        if adapter is None:
            raise QualityError(f"Agrégat {a['id']} : adaptateur inconnu {a['extraction']['adaptateur']}")
        rows, files = adapter(self, a)
        b = Built(a, files=files)
        b.messages += self._messages.pop(a["id"], [])
        order = [d["dimension"] for d in a["dimensions"]]
        # Premier chargement d'un agrégat : séries libres ; ensuite, toute série nouvelle exige --registre.
        reg = Registry(a["id"], allow_new=self.new_series or not (SERIES_DIR / f"{a['id']}.csv").exists())
        hist = bool(a.get("historique"))
        status = a.get("statut_obs_defaut", "A")
        seen_series, seen_obs = set(), set()
        for var, cats, unit, period, raw, f in rows:
            vid = self.var_ids[var]
            key = series_key(cats, order)
            sid = reg.get(vid, key)
            if sid not in seen_series:
                seen_series.add(sid)
                b.series.append({"id": sid, "aggregate_id": a["id"], "variable_id": vid, "series_key": key})
                b.series_dimensions += [{"series_id": sid, "dimension_id": d, "category_code": cats[d]} for d in order]
            start, end = periods.bounds(period, historical=hist)
            value, published = _number(raw)
            k = (sid, unit, period)
            if k in seen_obs:
                raise QualityError(f"Agrégat {a['id']} : observation en double {k}")
            seen_obs.add(k)
            b.observations.append({
                "series_id": sid, "unit_id": unit, "period": period, "period_start": start, "period_end": end,
                "value": value, "value_code": None, "published_value": published,
                "obs_status": status if value is not None else "O", "obs_flags": None, "conf_status": "F",
                "lower_bound": None, "upper_bound": None, "source_file_sha256": f.sha256,
                "extraction_cell_id": None, "comment": None})
        self._check(a, b)
        if self.save_registry:
            reg.save()
        return b

    # -- contrôles qualité (bloquants) --------------------------------------------------
    def _check(self, a: dict, b: Built) -> None:
        q = a.get("qualite") or {}
        if not b.observations:
            raise QualityError(f"Agrégat {a['id']} : aucune observation")
        if "couverture" in q:
            c = q["couverture"]
            expected = self.t.level_units(c["niveau"], c["decoupage"])
            if len(expected) != c["attendu"]:
                raise QualityError(f"Agrégat {a['id']} : {len(expected)} unités {c['niveau']} au référentiel, {c['attendu']} attendues")
            per = defaultdict(set)
            for o in b.observations:
                per[(o["series_id"], o["period"])].add(o["unit_id"])
            for (sid, period), got in per.items():
                if got != expected:
                    raise QualityError(f"Agrégat {a['id']} : série {sid} {period} couvre {len(got & expected)}/"
                                       f"{len(expected)} unités ; hors niveau : {sorted(got - expected)[:3]}")
            b.messages.append(f"couverture complète : {len(expected)} unités {c['niveau']}")
        sdims = {s["id"]: {d["dimension_id"]: d["category_code"] for d in b.series_dimensions if d["series_id"] == s["id"]}
                 for s in b.series}
        svar = {s["id"]: s["variable_id"] for s in b.series}
        for rule in q.get("sommes", []):
            vid, dim, total, tol = self.var_ids[rule["variable"]], rule["dimension"], rule["total"], rule["tolerance"]
            groups = defaultdict(lambda: [None, 0.0])
            for o in b.observations:
                if svar[o["series_id"]] != vid or o["value"] is None:
                    continue
                cats = sdims[o["series_id"]]
                rest = tuple(sorted((k, v) for k, v in cats.items() if k != dim))
                g = groups[(o["unit_id"], o["period"], rest)]
                if cats[dim] == total:
                    g[0] = o["value"]
                else:
                    g[1] += o["value"]
            worst, no_total = 0.0, 0
            for key, (tot, parts) in groups.items():
                if tot is None:
                    no_total += 1
                elif tot:
                    gap = abs(parts - tot) / tot
                    worst = max(worst, gap)
                    if gap > tol:
                        raise QualityError(f"Agrégat {a['id']} : somme {dim} ≠ total pour {key} ({gap:.2%} > {tol:.0%})")
            b.messages.append(f"somme {rule['variable']} par {dim} : écart maximal {worst:.2%} (tolérance {tol:.1%})"
                              + (f", {no_total} groupe(s) sans total non contrôlé(s)" if no_total else ""))
