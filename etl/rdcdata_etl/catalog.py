"""Catalogue déclaratif (ADR 0008) : chargement des YAML, validation et compilation en lignes SQL.

Les clés YAML sont en français ; les colonnes SQL en anglais. Le mappage est fait ici, table par table.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from pathlib import Path

import jsonschema
import yaml

from . import periods
from .paths import CATALOG, DB

# Fichier YAML → schéma JSON
FILES = {
    "vocabulaires.yml": "vocabulaires",
    "licences.yml": "licences",
    "organisations.yml": "organisations",
    "sources.yml": "sources",
    "themes.yml": "themes",
    "unites-mesure.yml": "unites-mesure",
    "classifications.yml": "classifications",
    "dimensions.yml": "dimensions",
    "variables.yml": "variables",
    "operations.yml": "operations",
    "methodes.yml": "methodes",
    "periodes.yml": "periodes",
    "territoire/niveaux.yml": "niveaux",
    "territoire/decoupages.yml": "decoupages",
    "plages-agregats.yml": "plages-agregats",
    "couverture.yml": "couverture",
}

# Vocabulaires semés dans la base connaissance ou admin plutôt que dans le catalogue
VOCAB_DB = {"entity_kind": "connaissance", "measure": "connaissance", "interval_type": "connaissance",
            "perspective": "connaissance", "task_kind": "admin"}
VOCAB_SPECIAL = {"obs_status", "conf_status"}


class CatalogError(ValueError):
    pass


@dataclass
class Catalog:
    data: dict[str, dict]
    aggregates: list[dict]
    databases: dict
    errors: list[str] = field(default_factory=list)

    def __getitem__(self, name: str) -> dict:
        return self.data[name]

    # Index pratiques -------------------------------------------------------
    @property
    def variables(self) -> dict[str, dict]:
        return {v["code"]: v for v in self["variables.yml"]["variables"]}

    @property
    def codelists(self) -> dict[str, dict]:
        out = {}
        for c in self["classifications.yml"]["classifications"]:
            for cl in c["codelists"]:
                out[cl["id"]] = {**cl, "classification": c["id"]}
        return out

    @property
    def dimensions(self) -> dict[str, dict]:
        return {d["id"]: d for d in self["dimensions.yml"]["dimensions"]}

    def theme_ids(self) -> dict[str, dict]:
        out = {}
        for pos_d, d in enumerate(self["themes.yml"]["domaines"], 1):
            dmeta = d.get("meta") or {}
            out[d["slug"]] = {"level": 1, "parent": None, "slug": d["slug"], "position": pos_d,
                              "label": d["libelles"]["fr"], "meta": dmeta, "domain_meta": dmeta}
            for pos_t, t in enumerate(d["themes"], 1):
                tid = f"{d['slug']}.{t['slug']}"
                out[tid] = {"level": 2, "parent": d["slug"], "slug": t["slug"], "position": pos_t,
                            "label": t["libelles"]["fr"], "meta": t.get("meta") or {}, "domain_meta": dmeta}
                for pos_s, s in enumerate(t.get("sous_themes") or [], 1):
                    out[f"{tid}.{s['slug']}"] = {"level": 3, "parent": tid, "slug": s["slug"], "position": pos_s,
                                                 "label": s["fr"], "meta": {}, "theme_meta": t.get("meta") or {},
                                                 "domain_meta": dmeta}
        return out


def _schema(name: str) -> dict:
    return json.loads((CATALOG / "schemas" / f"{name}.schema.json").read_text(encoding="utf-8"))


def load(root: Path = CATALOG) -> Catalog:
    data = {}
    for rel in FILES:
        data[rel] = yaml.safe_load((root / rel).read_text(encoding="utf-8"))
    aggs = [yaml.safe_load(p.read_text(encoding="utf-8")) | {"_fichier": p.name}
            for p in sorted((root / "agregats").glob("*.yml"))]
    dbs = json.loads((DB / "databases.json").read_text(encoding="utf-8"))
    return Catalog(data, aggs, dbs)


# ───────────────────────────── Validation ─────────────────────────────

def validate(cat: Catalog) -> list[str]:
    """Renvoie la liste des erreurs (vide si le catalogue est valide)."""
    errs: list[str] = []
    for rel, schema in FILES.items():
        v = jsonschema.Draft202012Validator(_schema(schema))
        for e in v.iter_errors(cat[rel]):
            errs.append(f"{rel} : {'/'.join(map(str, e.absolute_path))} : {e.message}")
    agg_validator = jsonschema.Draft202012Validator(_schema("agregat"))
    for a in cat.aggregates:
        for e in agg_validator.iter_errors({k: v for k, v in a.items() if k != "_fichier"}):
            errs.append(f"agregats/{a['_fichier']} : {'/'.join(map(str, e.absolute_path))} : {e.message}")
    if errs:
        return errs  # inutile de croiser des fichiers mal formés

    voc = cat["vocabulaires.yml"]
    codes = {k: {(t[0] if isinstance(t, list) else t["code"]) for t in v} for k, v in voc.items()}
    lic = {x["id"] for x in cat["licences.yml"]["licences"]}
    orgs = {x["id"] for x in cat["organisations.yml"]["organisations"]}
    srcs = {x["id"]: x for x in cat["sources.yml"]["sources"]}
    units = {u[0] for u in cat["unites-mesure.yml"]["unites_mesure"]}
    themes = cat.theme_ids()
    logical = set(cat.databases["logiques"])
    levels = {x["id"] for x in cat["territoire/niveaux.yml"]["niveaux"]}
    divisions = {x["id"] for x in cat["territoire/decoupages.yml"]["decoupages"]}
    ops = {x["id"] for x in cat["operations.yml"]["operations"]}
    methods = {x["id"] for x in cat["methodes.yml"]["methodes"]}
    codelists, dims, variables = cat.codelists, cat.dimensions, cat.variables
    natures_unc = {t["code"] for t in voc["data_nature"] if isinstance(t, dict) and t.get("requires_uncertainty")}

    def need(cond, msg):
        if not cond:
            errs.append(msg)

    for fichier, cle in (("licences.yml", "licences"), ("organisations.yml", "organisations"), ("sources.yml", "sources")):
        vus = [x["id"] for x in cat[fichier][cle]]
        doublons = sorted({i for i in vus if vus.count(i) > 1})
        need(not doublons, f"{fichier} : identifiant(s) en double {', '.join(doublons)}")
    for o in cat["organisations.yml"]["organisations"]:
        need(o["type"] in codes["organisation_kind"], f"organisation {o['id']} : type inconnu {o['type']}")
    for op in cat["operations.yml"]["operations"]:
        need(op["type"] in codes["operation_kind"], f"opération {op['id']} : type inconnu {op['type']}")
        need(op["producteur"] in orgs, f"opération {op['id']} : producteur inconnu {op['producteur']}")
    for s in srcs.values():
        need(s["producteur"] in orgs, f"source {s['id']} : producteur inconnu {s['producteur']}")
        need(s.get("diffuseur", s["producteur"]) in orgs, f"source {s['id']} : diffuseur inconnu")
        need(s["licence"] in lic, f"source {s['id']} : licence inconnue {s['licence']}")
        need(s["type"] in codes["source_type"], f"source {s['id']} : type inconnu {s['type']}")
        need(s["nature"] in codes["data_nature"], f"source {s['id']} : nature inconnue {s['nature']}")
    for t, info in themes.items():
        db = (info["meta"].get("base_d1", info.get("theme_meta", {}).get("base_d1", info["domain_meta"].get("base_d1"))))
        need(db is None or db in logical, f"thème {t} : base logique inconnue {db}")
    for v in variables.values():
        need(v["unite"] in units, f"variable {v['code']} : unité inconnue")
        need(v["type"] in codes["value_type"], f"variable {v['code']} : type inconnu")
        need(v.get("codelist_valeurs") is None or v["codelist_valeurs"] in codelists, f"variable {v['code']} : codelist inconnue")
    ids = [v["id"] for v in variables.values()]
    need(len(ids) == len(set(ids)), "variables : identifiants en double")
    for d in dims.values():
        need(d["classification"] in {c["id"] for c in cat["classifications.yml"]["classifications"]},
             f"dimension {d['id']} : classification inconnue")
    for lvl in cat["territoire/niveaux.yml"]["niveaux"]:
        need(lvl["famille"] in codes["territorial_family"], f"niveau {lvl['id']} : famille inconnue")
    for dv in cat["territoire/decoupages.yml"]["decoupages"]:
        need(dv["hierarchie"] in codes["hierarchy"], f"découpage {dv['id']} : hiérarchie inconnue")
    per_ids = {p["id"] for p in cat["periodes.yml"]["periodes"]}
    for p in cat["periodes.yml"]["periodes"]:
        need(p.get("parent") is None or p["parent"] in per_ids, f"période {p['id']} : parent inconnu")
        try:
            periods.edtf_bounds(p["edtf"])
        except ValueError as e:
            errs.append(f"période {p['id']} : {e}")
    for label, targets in cat["couverture.yml"]["demandes"].items():
        for t in targets:
            need(t in themes, f"couverture « {label} » : thème inexistant {t}")

    ranges = cat["plages-agregats.yml"]["plages"]
    seen_ids, seen_codes = set(), set()
    for a in cat.aggregates:
        f = f"agregats/{a['_fichier']}"
        need(a["id"] not in seen_ids, f"{f} : identifiant {a['id']} en double")
        need(a["code"] not in seen_codes, f"{f} : code {a['code']} en double")
        seen_ids.add(a["id"]); seen_codes.add(a["code"])
        dom = a["theme_principal"].split(".")[0]
        lo, hi = ranges.get(dom, (None, None))
        need(lo is not None and lo <= a["id"] <= hi, f"{f} : identifiant {a['id']} hors de la plage du domaine {dom}")
        need(a["base"] in logical, f"{f} : base logique inconnue {a['base']}")
        hist = bool(a.get("historique", False))
        need(hist == (a["base"] == "histoire"), f"{f} : « historique » ⇔ base histoire")
        for t in [a["theme_principal"], *a.get("themes_secondaires", [])]:
            need(t in themes, f"{f} : thème inconnu {t}")
        need(a["periodicite"] in codes["periodicity"], f"{f} : périodicité inconnue")
        need(a["nature"] in codes["data_nature"], f"{f} : nature inconnue")
        need(a.get("operation") is None or a["operation"] in ops, f"{f} : opération inconnue")
        need(a.get("methode") is None or a["methode"] in methods, f"{f} : méthode inconnue")
        if a["nature"] in natures_unc:
            need(a.get("incertitude") is not None and a.get("methode") is not None,
                 f"{f} : la nature {a['nature']} exige un type d'incertitude et une méthode (rapport 09)")
        if a.get("incertitude"):
            need(a["incertitude"]["type"] in codes["uncertainty_type"], f"{f} : type d'incertitude inconnu")
        need(a.get("statut_obs_defaut", "A") in codes["obs_status"], f"{f} : statut d'observation inconnu")
        for s in a["sources"]:
            need(s["id"] in srcs, f"{f} : source inconnue {s['id']}")
        for v in a["variables"]:
            need(v in variables, f"{f} : variable inconnue {v}")
        for d in a["dimensions"]:
            need(d["dimension"] in dims, f"{f} : dimension inconnue {d['dimension']}")
            cl = codelists.get(d["codelist"])
            need(cl is not None, f"{f} : codelist inconnue {d['codelist']}")
            if cl and d["dimension"] in dims:
                need(cl["classification"] == dims[d["dimension"]]["classification"],
                     f"{f} : la codelist {d['codelist']} n'appartient pas à la classification de {d['dimension']}")
        for n in a["niveaux"]:
            need(n["niveau"] in levels and n["decoupage"] in divisions, f"{f} : niveau ou découpage inconnu {n}")
        for n in a.get("notes", []):
            need(n["type"] in codes["note_kind"], f"{f} : type de note inconnu {n['type']}")
        # Pivot déclaratif : chaque colonne cible une variable de l'agrégat et des catégories existantes
        dim_cl = {d["dimension"]: d["codelist"] for d in a["dimensions"]}
        for col, spec in (a["extraction"].get("colonnes") or {}).items():
            need(spec.get("variable") in a["variables"], f"{f} : colonne {col} → variable hors agrégat")
            need(set(spec) - {"variable"} == set(dim_cl), f"{f} : colonne {col} : dimensions incomplètes")
            for dim, code in spec.items():
                if dim == "variable" or dim not in dim_cl or dim_cl[dim] not in codelists:
                    continue
                need(code in {c["code"] for c in codelists[dim_cl[dim]]["categories"]},
                     f"{f} : colonne {col} : catégorie {dim}={code} inconnue")
        for code, var in (a["extraction"].get("indicateurs") or {}).items():
            need(var in a["variables"], f"{f} : indicateur {code} → variable hors agrégat")
        agg_srcs = {s["id"] for s in a["sources"]}
        for req in a["extraction"].get("requetes") or []:
            need(req.get("source", a["sources"][0]["id"]) in agg_srcs, f"{f} : requête {req.get('flux')} → source hors agrégat")
            for code, var in (req.get("series") or {}).items():
                need(var in a["variables"], f"{f} : série {code} → variable hors agrégat")
        for col, var in (a["extraction"].get("montants") or {}).items():
            need(var in a["variables"], f"{f} : montant {col} → variable hors agrégat")
        for nom, spec in (a["extraction"].get("fichiers") or {}).items():
            for col, c in (spec.get("colonnes") or {}).items():
                need(c.get("variable") in a["variables"], f"{f} : {nom}, colonne {col} → variable hors agrégat")
    cat.errors = errs
    return errs


# ───────────────────────────── Compilation (catalogue YAML → lignes) ─────────────────────────────

def _term(t) -> dict:
    if isinstance(t, list):
        return {"code": t[0], "label": t[1], "extra": t[2] if len(t) > 2 else None}
    return {"code": t["code"], "label": t["libelle"], **{k: v for k, v in t.items() if k not in ("code", "libelle")}}


def vocabulary_rows(cat: Catalog, target_db: str) -> list[tuple[str, list[dict]]]:
    """Lignes des tables ref_* pour une base donnée (catalogue, connaissance, admin)."""
    out = []
    for name, terms in cat["vocabulaires.yml"].items():
        if name in VOCAB_SPECIAL or VOCAB_DB.get(name, "catalogue") != target_db:
            continue
        rows = []
        for pos, t in enumerate(terms, 1):
            x = _term(t)
            row = {"code": x["code"], "label": x["label"]}
            if name == "entity_kind":
                row["wikidata_class"] = x.get("extra")
                row["position"] = pos
            elif name in ("measure", "interval_type", "perspective", "task_kind"):
                row["description"] = x.get("description")
            else:
                row["description"] = x.get("description")
                row["position"] = pos
                if name == "data_nature":
                    row["requires_uncertainty"] = int(bool(x.get("requires_uncertainty")))
                if name == "unit_kind":
                    row["id_prefix"] = x.get("id_prefix")
            rows.append(row)
        out.append((f"ref_{name}", rows))
    return out


def catalogue_rows(cat: Catalog) -> list[tuple[str, list[dict]]]:
    """Toutes les lignes de métadonnées du catalogue, dans l'ordre des dépendances (ADR 0022)."""
    T: list[tuple[str, list[dict]]] = vocabulary_rows(cat, "catalogue")
    voc = cat["vocabulaires.yml"]
    T.append(("obs_status", [{"code": t["code"], "label": t["libelle"], "priority": t["priorite"]} for t in voc["obs_status"]]))
    T.append(("conf_status", [{"code": t[0], "label": t[1]} for t in voc["conf_status"]]))
    T.append(("licence", [{"id": x["id"], "name": x["nom"], "url": x.get("url"), "licence_class": x["classe"],
                           "redistribution": x["redistribution"], "commercial_use": int(x["usage_commercial"]),
                           "attribution_template": x.get("attribution"), "note": x.get("note")}
                          for x in cat["licences.yml"]["licences"]]))
    T.append(("organisation", [{"id": x["id"], "name": x["nom"], "acronym": x.get("sigle"), "kind": x["type"],
                                "url": x.get("url"), "wikidata_qid": x.get("wikidata")}
                               for x in cat["organisations.yml"]["organisations"]]))

    version = cat["themes.yml"]["version"]
    themes = cat.theme_ids()
    trows, layers, sdg, csa = [], [], [], []
    for tid, info in themes.items():  # ordre du YAML : parents avant enfants
        m, dm, tm = info["meta"], info["domain_meta"], info.get("theme_meta", {})
        db = m.get("base_d1", tm.get("base_d1", dm.get("base_d1")))
        nature = m.get("nature") or tm.get("nature") or dm.get("nature") or ["statistique"]
        flags = set(m.get("drapeaux") or tm.get("drapeaux") or [])
        trows.append({"id": tid, "parent_id": info["parent"], "level": info["level"], "slug": info["slug"],
                      "position": info["position"], "label": info["label"], "db_name": db,
                      "status": "prevu", "sensitive": int("sensible" in flags),
                      "is_historical": int("reference_historique" in flags or db == "histoire"),
                      "replaced_by": None, "since_version": version})
        layers += [{"theme_id": tid, "layer": n} for n in nature]
        sdg += [{"theme_id": tid, "target": str(o)} for o in (m.get("odd") or [])]
        csa += [{"theme_id": tid, "code": str(c)} for c in (m.get("csa") or [])]
    T += [("theme", trows), ("theme_layer", layers), ("theme_sdg", sdg), ("theme_csa", csa)]
    # Libellés anglais de la taxonomie → translation (?lang=en de l'API). Statut « a_relire » : rédigés lors de
    # l'état des lieux, jamais relus par un traducteur. source_hash = empreinte du libellé français traduit.
    T.append(("translation", theme_translations(cat)))

    T.append(("source", [{"id": s["id"], "producer_id": s["producteur"], "distributor_id": s.get("diffuseur"),
                          "title": s["titre"], "citation": s["citation"], "attribution": s["attribution"],
                          "landing_url": s["url"], "licence_id": s["licence"], "source_type": s["type"],
                          "nature": s["nature"], "published_at": s.get("publie_le"),
                          "producer_version": s.get("version_producteur"), "next_release_expected": None,
                          "caveats": s.get("avertissements"), "status": s.get("statut", "actif")}
                         for s in cat["sources.yml"]["sources"]]))
    T.append(("method", [{"id": m["id"], "label": m["libelle"], "description": m["description"],
                          "reference_url": m.get("url"), "citation": m.get("citation"),
                          "model_reference_year": m.get("annee_reference_modele")}
                         for m in cat["methodes.yml"]["methodes"]]))
    T.append(("operation", [{"id": o["id"], "title": o["titre"], "kind": o["type"], "producer_id": o.get("producteur"),
                             "periodicity": o.get("periodicite"), "methodology_url": o.get("methodologie_url"),
                             "description": o.get("description")} for o in cat["operations.yml"]["operations"]]))
    T.append(("unit_of_measure", [{"id": u[0], "label": u[1], "symbol": u[2] if len(u) > 2 else None}
                                  for u in cat["unites-mesure.yml"]["unites_mesure"]]))
    cls, cls_lists, cats = [], [], []
    for c in cat["classifications.yml"]["classifications"]:
        cls.append({"id": c["id"], "name": c["nom"], "description": c.get("description"), "kind": c["type"]})
        for cl in c["codelists"]:
            cls_lists.append({"id": cl["id"], "classification_id": c["id"], "version": cl["version"],
                              "valid_from": cl.get("debut"), "description": cl.get("description"),
                              "source_url": cl.get("source_url"), "licence_id": cl.get("licence"),
                              "is_territorial": int(bool(cl.get("territoriale")))})
            for pos, k in enumerate(cl["categories"], 1):
                lo, hi = (k.get("bornes") or [None, None])
                cats.append({"codelist_id": cl["id"], "code": k["code"], "label": k["libelle"],
                             "parent_code": k.get("parent"), "position": pos, "is_total": int(bool(k.get("total"))),
                             "lower_bound": lo, "upper_bound": hi, "entity_id": k.get("entite")})
    T += [("classification", cls), ("codelist", cls_lists), ("category", cats)]
    T.append(("dimension", [{"id": d["id"], "label": d["libelle"], "classification_id": d["classification"],
                             "description": d.get("description")} for d in cat["dimensions.yml"]["dimensions"]]))
    var_ids = {v["code"]: v["id"] for v in cat["variables.yml"]["variables"]}
    T.append(("variable", [{"id": v["id"], "code": v["code"], "name": v["nom"], "definition": v.get("definition"),
                            "unit_id": v["unite"], "unit_mult": v.get("multiplicateur", 0), "decimals": v.get("decimales"),
                            "value_type": v["type"], "value_codelist_id": v.get("codelist_valeurs"),
                            "additive_territory": int(v["additivite"][0]), "additive_categories": int(v["additivite"][1]),
                            "weight_variable_id": var_ids.get(v.get("ponderation"))}
                           for v in cat["variables.yml"]["variables"]]))
    T.append(("territorial_level", [{"id": x["id"], "name": x["nom"], "family": x["famille"], "rank": x["rang"]}
                                    for x in cat["territoire/niveaux.yml"]["niveaux"]]))
    T.append(("division_version", [{"id": x["id"], "hierarchy": x["hierarchie"], "label": x["libelle"],
                                    "valid_from": x["debut"], "valid_to": x.get("fin"), "legal_text": x.get("texte_legal"),
                                    "source_url": x.get("source_url"), "reliability": x["fiabilite"]}
                                   for x in cat["territoire/decoupages.yml"]["decoupages"]]))
    hp = []
    for p in cat["periodes.yml"]["periodes"]:
        smin, smax, emin, emax = periods.edtf_bounds(p["edtf"])
        hp.append({"id": p["id"], "parent_id": p.get("parent"), "kind": p["type"], "position": p.get("position"),
                   "label": p["libelle"], "edtf": p["edtf"], "start_min": smin, "start_max": smax,
                   "end_min": emin, "end_max": emax, "description": p.get("description"), "source": p.get("source")})
    T.append(("historical_period", hp))
    return T


def theme_translations(cat: Catalog) -> list[dict]:
    date = cat["themes.yml"].get("date") or cat["themes.yml"]["version"]
    rows = []
    for d in cat["themes.yml"]["domaines"]:
        nodes = [(d["slug"], d["libelles"])]
        for t in d["themes"]:
            tid = f"{d['slug']}.{t['slug']}"
            nodes.append((tid, t["libelles"]))
            nodes += [(f"{tid}.{x['slug']}", {"fr": x["fr"], "en": x.get("en")}) for x in t.get("sous_themes") or []]
        for tid, lab in nodes:
            if lab.get("en"):
                rows.append({"entity": "theme", "entity_id": tid, "field": "label", "lang": "en", "body": lab["en"],
                             "status": "a_relire", "source_hash": hashlib.sha256(lab["fr"].encode()).hexdigest()[:16],
                             "translator": None, "updated_at": date})
    return rows


def aggregate_rows(cat: Catalog) -> list[tuple[str, list[dict]]]:
    var_ids = {v["code"]: v["id"] for v in cat["variables.yml"]["variables"]}
    aggs, themes, sources, variables, dims, levels, notes, links = [], [], [], [], [], [], [], []
    note_id = 0
    for a in sorted(cat.aggregates, key=lambda x: x["id"]):
        inc = a.get("incertitude") or {}
        aggs.append({"id": a["id"], "code": a["code"], "operation_id": a.get("operation"), "db_name": a["base"],
                     "title": a["titre"], "description": a.get("description"), "periodicity": a["periodicite"],
                     "nature": a["nature"], "method_id": a.get("methode"), "uncertainty_type": inc.get("type"),
                     "confidence_level": inc.get("niveau_confiance"), "is_historical": int(bool(a.get("historique"))),
                     "status": a.get("statut", "publie"), "replaced_by": None,
                     "processing_level": a["traitement"]["niveau"],
                     "processing_description": a["traitement"].get("description"),
                     "default_obs_status": a.get("statut_obs_defaut", "A"), "structure_version": 1})
        themes.append({"aggregate_id": a["id"], "theme_id": a["theme_principal"], "role": "principal"})
        themes += [{"aggregate_id": a["id"], "theme_id": t, "role": "secondaire"} for t in a.get("themes_secondaires", [])]
        sources += [{"aggregate_id": a["id"], "source_id": s["id"], "role": s.get("role", "principale")} for s in a["sources"]]
        variables += [{"aggregate_id": a["id"], "variable_id": var_ids[v], "position": i, "decimals": None}
                      for i, v in enumerate(a["variables"], 1)]
        dims += [{"aggregate_id": a["id"], "position": i, "dimension_id": d["dimension"], "codelist_id": d["codelist"]}
                 for i, d in enumerate(a["dimensions"], 1)]
        levels += [{"aggregate_id": a["id"], "level_id": n["niveau"], "division_id": n["decoupage"]} for n in a["niveaux"]]
        for n in a.get("notes", []):
            # Identifiant de note déterministe : agrégat × 1000 + rang (stable entre exécutions)
            note_id = a["id"] * 1000 + len([x for x in notes if x["id"] // 1000 == a["id"]]) + 1
            notes.append({"id": note_id, "kind": n["type"], "body": " ".join(n["texte"].split())})
            links.append({"id": note_id, "note_id": note_id, "target_type": "aggregate", "target_id": str(a["id"]),
                          "period_start": None, "period_end": None, "unit_id": None})
    return [("aggregate", aggs), ("aggregate_theme", themes), ("aggregate_source", sources),
            ("aggregate_variable", variables), ("aggregate_dimension", dims), ("aggregate_level", levels),
            ("note", notes), ("note_link", links)]


# Clés primaires (pour les UPSERT)
PRIMARY_KEYS = {
    "theme_layer": ("theme_id", "layer"), "theme_sdg": ("theme_id", "target"), "theme_csa": ("theme_id", "code"),
    "category": ("codelist_id", "code"), "aggregate_theme": ("aggregate_id", "theme_id"),
    "aggregate_source": ("aggregate_id", "source_id"), "aggregate_variable": ("aggregate_id", "variable_id"),
    "aggregate_dimension": ("aggregate_id", "position"), "aggregate_level": ("aggregate_id", "level_id", "division_id"),
    "unit_membership": ("unit_id", "division_id"), "unit_code": ("system", "code", "unit_id", "valid_from"),
    "unit_name": ("unit_id", "lang", "name", "name_type"), "etl_run_input": ("run_id", "source_file_sha256"),
    "source_file": ("sha256",), "translation": ("entity", "entity_id", "field", "lang"), "series": ("id",), "series_dimension": ("series_id", "dimension_id"),
    "aggregate_state": ("aggregate_id",), "load_state": ("id",),
}


def primary_key(table: str) -> tuple[str, ...]:
    if table in PRIMARY_KEYS:
        return PRIMARY_KEYS[table]
    if table.startswith("ref_") or table in ("obs_status", "conf_status"):
        return ("code",)
    return ("id",)
