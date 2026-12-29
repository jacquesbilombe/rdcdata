"""Génération SQL, registre des séries, garde-fou wrangler."""

import sqlite3

import pytest

from rdcdata_etl import load, publish, sql
from rdcdata_etl.paths import MIGRATIONS
from rdcdata_etl.series import FACTOR, Registry, RegistryError, series_key
from rdcdata_etl.util import slugify, sql_lit


def test_litteraux_sql():
    assert sql_lit(None) == "NULL"
    assert sql_lit("Kasaï-l'Oriental") == "'Kasaï-l''Oriental'"
    assert sql_lit(True) == "1"
    assert sql_lit(float("nan")) == "NULL"


def test_slug():
    assert slugify("Kasaï-Oriental") == "kasai-oriental"
    assert slugify("Mbuji-Mayi / Bipemba") == "mbuji-mayi-bipemba"


def test_insert_decoupe_sous_100_ko():
    rows = [{"id": i, "label": "x" * 200} for i in range(2000)]
    stmts = sql.upsert("t", rows)
    assert len(stmts) > 1
    assert all(len(s.encode()) < 100_000 for s in stmts)


def test_cle_de_serie_canonique():
    assert series_key({"AGE": "Y0T4", "SEXE": "F"}, ["SEXE", "AGE"]) == "SEXE=F|AGE=Y0T4"
    assert series_key({}, []) == ""


def test_registre_des_series_stable(tmp_path, monkeypatch):
    monkeypatch.setattr("rdcdata_etl.series.DIR", tmp_path)
    r = Registry(1001)
    a, b = r.get(1, "SEXE=F"), r.get(1, "SEXE=M")
    assert (a, b) == (1001 * FACTOR + 1, 1001 * FACTOR + 2)
    r.save()
    r2 = Registry(1001)
    assert r2.get(1, "SEXE=M") == b and r2.get(1, "SEXE=_T") == 1001 * FACTOR + 3


def _rel(v, sha, current=1):
    return {"id": f"1001@{v}", "version": v, "content_sha256": sha, "is_current": current}


def test_millesimes():
    first = publish.next_release(1001, "abc", [], None)
    assert (first.version, first.kind, first.new) == ("1.0.0", "initiale", True)
    same = publish.next_release(1001, "abc", [_rel("1.0.0", "abc")], "1001@1.0.0")
    assert same.unchanged and not same.new
    rev = publish.next_release(1001, "def", [_rel("1.0.0", "abc")], "1001@1.0.0")
    assert (rev.id, rev.kind, rev.new) == ("1001@1.1.0", "revision", True)


def test_millesime_repris_si_la_base_cible_n_est_pas_a_jour():
    """Revue de code B1 : catalogue à jour mais observations non chargées → reprise, pas « inchangé »."""
    r = publish.next_release(1001, "abc", [_rel("1.0.0", "abc")], None)
    assert (r.kind, r.id, r.unchanged, r.new) == ("reprise", "1001@1.0.0", False, False)
    # Millésime enregistré mais jamais rendu courant (échec avant la finalisation) : repris tel quel
    orphan = publish.next_release(1001, "def", [_rel("1.0.0", "abc"), _rel("1.1.0", "def", 0)], "1001@1.0.0")
    assert (orphan.kind, orphan.id, orphan.new) == ("reprise", "1001@1.1.0", False)


def test_version_suit_le_plus_grand_millesime():
    """Revue de code B2 : un retour au 1.0.0 ne doit jamais réécrire le 1.1.0 existant."""
    r = publish.next_release(1001, "ghi", [_rel("1.0.0", "abc"), _rel("1.1.0", "def", 0)], "1001@1.0.0")
    assert r.id == "1001@1.2.0"


def _stats_db():
    con = sqlite3.connect(":memory:")
    con.executescript((MIGRATIONS / "stats" / "0001_init.sql").read_text(encoding="utf-8"))
    con.execute("INSERT INTO series VALUES (10010000001, 1001, 1, '')")
    return con


def _load(con, release, values):
    rows = [{"series_id": 10010000001, "unit_id": u, "period": "2020", "period_start": 2020.0, "period_end": 2021.0,
             "value": v, "value_code": None, "published_value": None, "obs_status": "A", "obs_flags": None,
             "conf_status": "F", "lower_bound": None, "upper_bound": None, "release_id": release,
             "source_file_sha256": None, "extraction_cell_id": None, "comment": None} for u, v in values.items()]
    stmts = (sql.insert("observation_staging", rows) if rows else []) + publish._swap(
        10010000000, 10019999999, release, "2026-12-28T00:00:00Z")
    con.executescript("BEGIN;\n" + "\n".join(stmts) + "\nCOMMIT;")


def test_bascule_garde_le_millesime_d_apparition_et_archive_les_revisions():
    """Revue de code I1 : une valeur inchangée garde son millésime d'origine ; une révision est archivée."""
    con = _stats_db()
    _load(con, "1001@1.0.0", {"a": 1.0, "b": 2.0})
    _load(con, "1001@1.1.0", {"a": 1.0, "b": 2.0, "c": 3.0})           # ajout de c
    _load(con, "1001@1.2.0", {"a": 1.5, "c": 3.0})                       # révision de a, suppression de b
    cur = dict(con.execute("SELECT unit_id, release_id FROM observation").fetchall())
    assert cur == {"a": "1001@1.2.0", "c": "1001@1.1.0"}
    rev = con.execute("SELECT unit_id, release_id, value, change_kind, superseded_by FROM observation_revision "
                      "ORDER BY unit_id").fetchall()
    assert rev == [("a", "1001@1.0.0", 1.0, "revision", "1001@1.2.0"),
                   ("b", "1001@1.0.0", 2.0, "suppression", "1001@1.2.0")]
    assert con.execute("SELECT count(*) FROM observation_staging").fetchone()[0] == 0


def test_registre_des_series_refuse_les_doublons(tmp_path, monkeypatch):
    """Revue de code I4 : deux séries avec le même identifiant après une fusion git."""
    monkeypatch.setattr("rdcdata_etl.series.DIR", tmp_path)
    (tmp_path / "1001.csv").write_text("id,variable_id,series_key\n10010000001,1,SEXE=F\n10010000001,1,SEXE=M\n")
    with pytest.raises(RegistryError):
        Registry(1001)


def test_registre_des_series_ferme_sans_drapeau(tmp_path, monkeypatch):
    monkeypatch.setattr("rdcdata_etl.series.DIR", tmp_path)
    (tmp_path / "1001.csv").write_text("id,variable_id,series_key\n10010000001,1,SEXE=F\n")
    r = Registry(1001, allow_new=False)
    assert r.get(1, "SEXE=F") == 10010000001
    with pytest.raises(RegistryError):
        r.get(1, "SEXE=M")


def test_decoupage_en_octets_utf8():
    rows = [{"id": i, "label": "é" * 300} for i in range(1000)]
    assert all(len(s.encode()) < 100_000 for s in sql.upsert("t", rows))


def test_upsert_limite_les_colonnes_reecrites():
    stmt = sql.upsert("unit", [{"id": "cd", "name": "RDC", "seat_unit_id": None}], update=["name"])[0]
    assert "name=excluded.name" in stmt and "seat_unit_id=excluded" not in stmt


@pytest.mark.parametrize("args", [("d1", "execute", "x", "--remote"), ("d1", "execute", "x"), ("deploy",),
                                  ("d1", "execute", "x", "--local", "--remote=true"), ("deploy", "--local")])
def test_wrangler_refuse_tout_sauf_local(args):
    with pytest.raises(load.WranglerError):
        load.wrangler(*args)
