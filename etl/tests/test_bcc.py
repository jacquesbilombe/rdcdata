"""Lecture des exports manuels de la BCC (ADR 0027) : hors ligne, sur des dossiers temporaires."""

import pytest

from rdcdata_etl.sources import bcc

ENTETE = '﻿"Période","Taux directeur BCC","Facilités permanentes"\n'


def _export(racine, date, contenu, nom="taux-interet.csv"):
    d = racine / date
    d.mkdir(parents=True)
    (d / nom).write_text(contenu, encoding="utf-8")
    (d / "export.yml").write_text(
        f"date: {date}\nfichiers:\n  {nom}: {{page: /statistiques/secteur-monetaire/taux-interet}}\n", encoding="utf-8")
    return d


def test_fusion_le_plus_recent_l_emporte(tmp_path):
    _export(tmp_path, "2026-12-29", ENTETE + '"2026-10","12.5","16.5"\n"2026-11","12.5",""\n')
    _export(tmp_path, "2027-01-05", ENTETE + '"2026-11","12","16"\n"2026-12","12",""\n')
    fusion, fichiers = bcc.valeurs("taux-interet.csv", {"Taux directeur BCC": {}}, tmp_path)
    assert {k: v[0] for k, v in fusion.items()} == {
        ("Taux directeur BCC", "2026-10"): "12.5",
        ("Taux directeur BCC", "2026-11"): "12",      # révisé par l'export suivant
        ("Taux directeur BCC", "2026-12"): "12",
    }
    assert [c.retrieved_at for c in fichiers] == ["2026-12-29T00:00:00Z", "2027-01-05T00:00:00Z"]
    assert fichiers[0].url == "https://www.bcc.cd/statistiques/secteur-monetaire/taux-interet"


def test_cellules_vides_ignorees(tmp_path):
    _export(tmp_path, "2026-12-29", ENTETE + '"2026-11","12.5",""\n')
    fusion, _ = bcc.valeurs("taux-interet.csv", {"Facilités permanentes": {}}, tmp_path)
    assert fusion == {}


def test_colonne_renommee_bloquante(tmp_path):
    _export(tmp_path, "2026-12-29", ENTETE + '"2026-11","12.5","16.5"\n')
    with pytest.raises(bcc.ExportError, match="colonnes absentes"):
        bcc.valeurs("taux-interet.csv", {"Taux directeur": {}}, tmp_path)


def test_export_yml_obligatoire_et_coherent(tmp_path):
    d = _export(tmp_path, "2026-12-29", ENTETE)
    (d / "export.yml").unlink()
    with pytest.raises(bcc.ExportError, match="export.yml absent"):
        bcc.exports(tmp_path)
    (d / "export.yml").write_text("date: 2026-12-30\nfichiers: {}\n", encoding="utf-8")
    with pytest.raises(bcc.ExportError, match="différente du nom"):
        bcc.exports(tmp_path)


def test_aberrants():
    serie = {f"2017-06-{j:02d}": 1480.0 + j for j in range(20, 30)}
    serie |= {"2017-07-03": 921.29, "2017-07-04": 921.66, "2017-07-06": 1523.4, "2017-07-07": 1525.6}
    assert set(bcc.aberrants(serie, 7, 0.15)) == {"2017-07-03", "2017-07-04"}
