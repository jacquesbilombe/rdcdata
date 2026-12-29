"""Jeu de données minimal pour les tests de l'API (apps/api/test/fixtures.ts).

Généré depuis le catalogue réel (métadonnées complètes) + quelques unités et observations écrites à la main :
les tests du Worker restent indépendants du cache et des téléchargements. Régénérer après un changement de
schéma ou de catalogue : `uv run --project etl rdcdata-etl fixtures-api`.
"""

from __future__ import annotations

import json

from . import catalog, periods, sql
from .paths import ROOT

OUT = ROOT / "apps" / "api" / "test" / "fixtures.ts"
RELEASES = {1001: "1001@1.0.0", 6001: "6001@1.0.0"}


def _unit(uid, kind, name, pcode, legacy, level, parent):
    return (
        {"id": uid, "kind": kind, "name": name, "valid_from": None, "valid_to": None, "date_precision": None,
         "status": "officiel", "seat_unit_id": None, "geometry_type": "polygone", "area_km2": None,
         "area_source": None, "geom_r2_key": None, "geom_quality": None, "note": None},
        [{"unit_id": uid, "system": "pcode_codab_2026", "code": pcode, "valid_from": "", "valid_to": None,
          "source_id": "hdx.cod-ab-cod", "source_version": None},
         {"unit_id": uid, "system": "pcode_v01", "code": legacy, "valid_from": "", "valid_to": None,
          "source_id": "hdx.cod-ab-cod", "source_version": None}],
        {"unit_id": uid, "lang": "fr", "name": name, "name_type": "officiel", "pejorative": 0, "valid_from": None,
         "valid_to": None, "source": "hdx.cod-ab-cod"},
        {"unit_id": uid, "division_id": "adm-2015", "level_id": level, "parent_id": parent},
    )


def _obs(series_id, unit, period, value, release, status="E"):
    start, end = periods.bounds(period)
    return {"series_id": series_id, "unit_id": unit, "period": period, "period_start": start, "period_end": end,
            "value": value, "value_code": None, "published_value": None, "obs_status": status, "obs_flags": None,
            "conf_status": "F", "lower_bound": None, "upper_bound": None, "release_id": release,
            "source_file_sha256": None, "extraction_cell_id": None, "comment": None}


def build() -> dict[str, list[str]]:
    cat = catalog.load()
    keep = {a["id"] for a in cat.aggregates} & set(RELEASES)
    cat.aggregates = [a for a in cat.aggregates if a["id"] in keep]

    units = [_unit("cd", "pays", "République démocratique du Congo", "COD", "CD", "ADM0", None),
             _unit("cd.prov.kinshasa", "province", "Kinshasa", "COD.001", "CD10", "ADM1", "cd"),
             _unit("cd.prov.kongo-central", "province", "Kongo-Central", "COD.002", "CD20", "ADM1", "cd")]
    c: list[str] = []
    for table, rows in catalog.catalogue_rows(cat):
        c += sql.upsert(table, rows)
    c += sql.upsert("unit", [u[0] for u in units])
    c += sql.upsert("unit_code", [x for u in units for x in u[1]])
    c += sql.upsert("unit_name", [u[2] for u in units])
    c += sql.upsert("unit_membership", [u[3] for u in units])
    for table, rows in catalog.aggregate_rows(cat):
        c += sql.upsert(table, rows)
    c += sql.upsert("etl_run", [{"id": "test", "pipeline": "rdcdata-etl", "started_at": "2026-12-28T00:00:00Z",
                                 "ended_at": "2026-12-28T00:01:00Z", "status": "succes", "git_commit": None,
                                 "lockfile_sha256": None, "container_image": None, "params_json": None,
                                 "triggered_by": "test"}])
    c += sql.upsert("data_release", [
        {"id": rid, "aggregate_id": agg, "version": "1.0.0", "released_at": "2026-12-28T00:01:00Z",
         "kind": "initiale", "notes": None, "run_id": "test",
         "r2_parquet_key": f"agregats/{agg}/1.0.0/observations.parquet", "content_sha256": "test", "doi": None,
         "is_current": 1} for agg, rid in RELEASES.items()])

    # 1001 : SEXE × AGE ; séries 1 (_T,_T) et 2 (F,_T) sur deux provinces
    s = [{"id": 10010000001, "aggregate_id": 1001, "variable_id": 1, "series_key": "SEXE=_T|AGE=_T"},
         {"id": 10010000002, "aggregate_id": 1001, "variable_id": 1, "series_key": "SEXE=F|AGE=_T"},
         {"id": 60010000001, "aggregate_id": 6001, "variable_id": 15, "series_key": ""}]
    sd = [{"series_id": 10010000001, "dimension_id": "SEXE", "category_code": "_T"},
          {"series_id": 10010000001, "dimension_id": "AGE", "category_code": "_T"},
          {"series_id": 10010000002, "dimension_id": "SEXE", "category_code": "F"},
          {"series_id": 10010000002, "dimension_id": "AGE", "category_code": "_T"}]
    obs = [_obs(10010000001, "cd.prov.kinshasa", "2020", 14970460, RELEASES[1001]),
           _obs(10010000001, "cd.prov.kongo-central", "2020", 6385508, RELEASES[1001]),
           _obs(10010000002, "cd.prov.kinshasa", "2020", 7417063, RELEASES[1001]),
           _obs(10010000002, "cd.prov.kongo-central", "2020", 3221524, RELEASES[1001]),
           _obs(60010000001, "cd", "2012", 78.9, RELEASES[6001], "X"),
           _obs(60010000001, "cd", "2020", 85.3, RELEASES[6001], "X")]
    st = sql.upsert("series", s) + sql.upsert("series_dimension", sd) + sql.insert("observation", obs)

    k = [x for t, rows in catalog.vocabulary_rows(cat, "connaissance") for x in sql.upsert(t, rows)]
    perspective = catalog._term(cat["vocabulaires.yml"]["perspective"][0])["code"]
    k += sql.upsert("citation", [{"id": "test-citation", "csl_json": json.dumps({"title": "Source de test"}),
                                  "url": None, "licence_id": None, "perspective": perspective, "accessed_at": None}])
    base = {"description": None, "wikidata_qid": None, "edtf": None, "start_min": None, "end_max": None,
            "is_historical": 0, "sensitivity": "faible", "min_geo_level": None, "entered_by": "test",
            "entry_method": "humain", "reviewed_at": None}
    k += sql.upsert("entity", [
        {**base, "id": "fleuve-congo", "kind": "element-geographique", "label": "Fleuve Congo",
         "wikidata_qid": "Q3503", "status": "publie", "reviewed_by": "relecteur"},
        {**base, "id": "brouillon-test", "kind": "element-geographique", "label": "Brouillon non publié",
         "status": "brouillon", "reviewed_by": None},
        {**base, "id": "epidemie-test", "kind": "epidemie", "label": "Épidémie de test", "sensitivity": "elevee",
         "min_geo_level": "ADM0", "status": "publie", "reviewed_by": "relecteur"}])
    # Bilans : l'un au niveau national (publiable), l'autre provincial, plus fin que min_geo_level (ADR 0016).
    est = {"measure": "morts_violentes", "central_value": None, "interval_type": "fourchette_source",
           "as_of_edtf": "2020", "period_edtf": "2019/2020", "method": "comptage", "citation_id": "test-citation",
           "citation_locator": None, "contested_by": None, "is_preferred": 0, "preferred_reason": None,
           "status": "publie", "entered_by": "test", "entry_method": "humain", "reviewed_by": "relecteur",
           "reviewed_at": None}
    k += sql.upsert("estimate", [
        {**est, "id": "est-national", "entity_id": "epidemie-test", "unit_id": "cd", "lower_value": 10,
         "upper_value": 20},
        {**est, "id": "est-provincial", "entity_id": "epidemie-test", "unit_id": "cd.prov.kinshasa",
         "lower_value": 1, "upper_value": 5}])
    return {"CATALOGUE": c, "STATS": st, "CONNAISSANCE": k}


def write() -> None:
    parts = ["// FICHIER GÉNÉRÉ par `uv run --project etl rdcdata-etl fixtures-api` (etl/rdcdata_etl/fixtures.py).",
             "// Jeu de données minimal des tests de l'API ; ne pas modifier à la main.", ""]
    for name, stmts in build().items():
        parts.append(f"export const {name}: string[] = {json.dumps(stmts, ensure_ascii=False, indent=1)};")
        parts.append("")
    OUT.write_text("\n".join(parts), encoding="utf-8")
    print(f"{OUT} écrit")
