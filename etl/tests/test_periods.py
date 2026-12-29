"""Grammaire des périodes (ADR 0004)."""

import pytest

from rdcdata_etl import periods


@pytest.mark.parametrize(
    "period, start, end",
    [
        ("2020", 2020.0, 2021.0),
        ("2020-S2", 2020.5, 2021.0),
        ("2020-Q1", 2020.0, pytest.approx(2020 + 91 / 366)),
        ("2020-12", pytest.approx(2020 + 335 / 366), 2021.0),
        ("2020-12-31", pytest.approx(2020 + 365 / 366), 2021.0),
        ("2019/2023", 2019.0, 2024.0),
    ],
)
def test_bornes(period, start, end):
    assert periods.bounds(period) == (start, end)


def test_semaine_iso_chevauchant_l_annee():
    start, end = periods.bounds("2020-W53")
    assert 2020.98 < start < 2021 < end


@pytest.mark.parametrize("bad", ["20", "2020-13", "2020-Q5", "2020-W54", "2020-02-30", "2023/2019", "-1000", "2020~"])
def test_periodes_invalides(bad):
    with pytest.raises(ValueError):
        periods.bounds(bad)


def test_historique_accepte_annees_negatives_et_qualificatifs():
    assert periods.bounds("-1000~", historical=True) == (-1000.0, -999.0)
    assert periods.bounds("1885?/1908", historical=True) == (1885.0, 1909.0)


def test_edtf_intervalle_ouvert():
    assert periods.edtf_bounds("../1380~") == (None, None, 1380.0, 1381.0)
    smin, smax, emin, emax = periods.edtf_bounds("1960-06-30/1965-11-24")
    assert 1960.49 < smin < smax < 1960.5 and 1965.89 < emin < emax < 1965.9
