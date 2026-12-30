"""API DHS : lecture et sélection des valeurs, hors ligne."""

import pytest

from rdcdata_etl.sources import dhs

PROVINCES = {"KWANGO": "cd.prov.kwango", "KINSHASA": "cd.prov.kinshasa", "KONGO CENTRAL": "cd.prov.kongo-central",
             "KASAI ORIENTAL": "cd.prov.kasai-oriental"}


def ligne(ind, label, valeur, rang=1, pref=1, periode="", total=0, enquete="CD2023DHS"):
    return {"IndicatorId": ind, "CharacteristicLabel": label, "Value": valeur, "LevelRank": rang, "IsPreferred": pref,
            "ByVariableLabel": periode, "IsTotal": total, "SurveyId": enquete, "SurveyYear": 2023}


def test_selection_provinces_et_national_de_meme_periode():
    dix, cinq = "Ten years preceding the survey", "Five years preceding the survey"
    prov = [
        ligne("CM_ECMR_C_U5M", "..Kwango", 120, periode=dix),
        ligne("CM_ECMR_C_U5M", "Bas-Congo", 80, periode=dix),                   # ancien nom
        ligne("CM_ECMR_C_U5M", "..Kasai-Oriental (>= 2015)", 95, periode=dix),
        ligne("CM_ECMR_C_U5M", "Bandundu", 110, rang="", periode=dix),           # ancienne province : écartée
        ligne("RH_DELA_C_SKP", "Kinshasa", 98.1, pref=0, periode="Three years preceding the survey"),
        ligne("RH_DELA_C_SKP", "Kinshasa", 98.5, periode="Two years preceding the survey"),
    ]
    nat = [ligne("CM_ECMR_C_U5M", "Total", 93, rang="", periode=cinq, total=1),
           ligne("CM_ECMR_C_U5M", "Total", 101, rang="", pref=0, periode=dix, total=1),
           ligne("RH_DELA_C_SKP", "Total", 85, rang="", periode="Two years preceding the survey", total=1)]
    assert sorted(dhs.selection(nat, prov, PROVINCES)) == sorted([
        ("CM_ECMR_C_U5M", "cd.prov.kwango", 120), ("CM_ECMR_C_U5M", "cd.prov.kongo-central", 80),
        ("CM_ECMR_C_U5M", "cd.prov.kasai-oriental", 95), ("CM_ECMR_C_U5M", "cd", 101),   # 10 ans, pas 5
        ("RH_DELA_C_SKP", "cd.prov.kinshasa", 98.5), ("RH_DELA_C_SKP", "cd", 85)])


def test_region_inconnue_bloquante():
    with pytest.raises(dhs.DhsError, match="sans province"):
        dhs.selection([], [ligne("X", "..Atlantide", 1)], PROVINCES)


def test_national_absent_bloquant():
    with pytest.raises(dhs.DhsError, match="valeur\\(s\\) nationale"):
        dhs.selection([], [ligne("X", "Kinshasa", 1)], PROVINCES)


def test_reponse_sur_plusieurs_pages_refusee():
    with pytest.raises(dhs.DhsError, match="plusieurs pages"):
        dhs.lire({"TotalPages": 2, "RecordsReturned": 1000, "RecordCount": 1500, "Data": []}, "CD2023DHS")
    with pytest.raises(dhs.DhsError, match="autres enquêtes"):
        dhs.lire({"TotalPages": 1, "RecordsReturned": 1, "RecordCount": 1, "Data": [ligne("X", "Kinshasa", 1, enquete="CD2013DHS")]},
                 "CD2023DHS")


def test_url():
    assert dhs.url("CD2023DHS", ["A", "B"], "subnational") == (
        "https://api.dhsprogram.com/rest/dhs/data?surveyIds=CD2023DHS&indicatorIds=A,B&breakdown=subnational&perpage=1000&f=json")
    with pytest.raises(dhs.DhsError):
        dhs.url("CG2023DHS", ["A"], "national")
