"""Adaptateur FMI (SDMX-JSON 2.0) : lecture hors ligne d'une réponse de forme réelle."""

import pytest

from rdcdata_etl.sources import fmi

REPONSE = {
    "meta": {},
    "data": {
        "structures": [{"dimensions": {
            "series": [
                {"id": "COUNTRY", "values": [{"id": "COD"}]},
                {"id": "INDICATOR", "values": [{"id": "XDC_USD"}]},
                {"id": "TYPE_OF_TRANSFORMATION", "values": [{"id": "PA_RT"}, {"id": "EOP_RT"}]},
                {"id": "FREQUENCY", "values": [{"id": "M"}]},
            ],
            "observation": [{"id": "TIME_PERIOD", "values": [{"value": "2025-M12"}, {"value": "2026-M01"}]}],
        }}],
        "dataSets": [{"series": {
            "0:0:0:0": {"observations": {"0": ["2180.5"], "1": ["2191.66"]}},
            "0:0:1:0": {"observations": {"1": ["2138.44"], "0": [None]}},
        }}],
    },
}


def test_lecture_sdmx_json():
    lignes = fmi.lire(REPONSE)
    assert {"COUNTRY": "COD", "INDICATOR": "XDC_USD", "TYPE_OF_TRANSFORMATION": "PA_RT", "FREQUENCY": "M",
            "periode": "2026-01", "valeur": 2191.66} in lignes
    assert len(lignes) == 4
    assert [l for l in lignes if l["valeur"] is None][0]["periode"] == "2025-12"


@pytest.mark.parametrize("brut, attendu", [("2026-M01", "2026-01"), ("2026-Q1", "2026-Q1"), ("2025", "2025")])
def test_periodes(brut, attendu):
    assert fmi.periode(brut) == attendu


def test_pays_et_cle_controles():
    autre = {"data": {**REPONSE["data"], "structures": [{"dimensions": {
        **REPONSE["data"]["structures"][0]["dimensions"],
        "series": [{"id": "COUNTRY", "values": [{"id": "COG"}]}] + REPONSE["data"]["structures"][0]["dimensions"]["series"][1:],
    }}]}}
    with pytest.raises(ValueError, match="Pays inattendu"):
        fmi.lire(autre)
    with pytest.raises(ValueError, match="doit commencer"):
        fmi.donnees("IMF.STA/ER", "*.XDC_USD.*.M")
    with pytest.raises(ValueError):
        fmi.periode("2026-W01")


def test_url():
    assert fmi.url("IMF.STA/ER", "COD.XDC_USD.*.M") == \
        "https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/ER/+/COD.XDC_USD.*.M"
