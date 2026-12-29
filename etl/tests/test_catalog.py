"""Catalogue déclaratif : validité, couverture des domaines demandés, compilation SQL contre les migrations."""

import copy
import sqlite3

import pytest

from rdcdata_etl import catalog, sql
from rdcdata_etl.paths import MIGRATIONS


@pytest.fixture(scope="module")
def cat():
    return catalog.load()


def test_catalogue_valide(cat):
    assert catalog.validate(cat) == []


def test_couverture_des_domaines_demandes(cat):
    themes = cat.theme_ids()
    demandes = cat["couverture.yml"]["demandes"]
    assert len(demandes) >= 30
    for label, cibles in demandes.items():
        assert any(t in themes for t in cibles), label


def test_taxonomie_complete(cat):
    """Revue B1 : la taxonomie ne doit pas être tronquée (rapport 07 : 25 domaines)."""
    niveaux = [i["level"] for i in cat.theme_ids().values()]
    assert niveaux.count(1) == 25 and niveaux.count(2) >= 160 and niveaux.count(3) >= 500


def test_identifiants_d_agregats_dans_leur_plage(cat):
    plages = cat["plages-agregats.yml"]["plages"]
    bornes = sorted(plages.values())
    assert all(a[1] < b[0] for a, b in zip(bornes, bornes[1:])), "plages qui se chevauchent"


@pytest.mark.parametrize(
    "mutation, message",
    [
        (lambda c: c.aggregates[0].update(id=5001), "hors de la plage"),
        (lambda c: c.aggregates[0].update(base="histoire"), "historique"),
        (lambda c: c.aggregates[0].update(theme_principal="population.inexistant"), "thème inconnu"),
        (lambda c: c.aggregates[0]["dimensions"][0].update(codelist="AGE.CODPS_2020"), "n'appartient pas"),
        (lambda c: c["sources.yml"]["sources"][0].update(licence="MIT"), "licence inconnue"),
        (lambda c: c["couverture.yml"]["demandes"].update(test=["nulle.part"]), "thème inexistant"),
        (lambda c: c.aggregates[0].update(nature="modelise"), "exige un type d'incertitude"),
        (lambda c: c["licences.yml"]["licences"].append(dict(c["licences.yml"]["licences"][0])), "en double"),
    ],
)
def test_erreurs_detectees(cat, mutation, message):
    c = copy.deepcopy(cat)
    mutation(c)
    errs = catalog.validate(c)
    assert any(message in e for e in errs), errs


def _db(schema: str) -> sqlite3.Connection:
    con = sqlite3.connect(":memory:")
    con.execute("PRAGMA foreign_keys = ON")
    for f in sorted((MIGRATIONS / schema).glob("*.sql")):
        con.executescript(f.read_text(encoding="utf-8"))
    return con


def test_compilation_sql_du_catalogue(cat):
    con = _db("catalogue")
    stmts = []
    for table, rows in catalog.catalogue_rows(cat) + catalog.aggregate_rows(cat):
        stmts += sql.upsert(table, rows)
    script = sql.script(stmts, "test")
    con.executescript("BEGIN;\n" + script + "COMMIT;")
    assert con.execute("PRAGMA foreign_key_check").fetchall() == []
    assert con.execute("SELECT count(*) FROM aggregate").fetchone()[0] == len(cat.aggregates)
    # Idempotence : rejouer le même script ne change rien et n'échoue pas
    con.executescript("BEGIN;\n" + script + "COMMIT;")
    assert con.execute("SELECT count(*) FROM theme").fetchone()[0] == len(cat.theme_ids())


def test_vocabulaires_de_la_connaissance(cat):
    con = _db("connaissance")
    stmts = [s for t, rows in catalog.vocabulary_rows(cat, "connaissance") for s in sql.upsert(t, rows)]
    con.executescript("BEGIN;\n" + sql.script(stmts, "test") + "COMMIT;")
    assert con.execute("SELECT count(*) FROM ref_entity_kind").fetchone()[0] >= 40


def test_toutes_les_migrations_s_appliquent():
    for schema in ("catalogue", "stats", "connaissance", "extraction", "geo", "recherche", "admin"):
        _db(schema)


def test_prefixes_du_referentiel_alignes_sur_le_vocabulaire(cat):
    """Revue de la documentation : le préfixe codé dans territory.py doit suivre ref_unit_kind.id_prefix."""
    from rdcdata_etl import territory

    prefixes = {t["code"]: t.get("id_prefix") for t in cat["vocabulaires.yml"]["unit_kind"]}
    for kind, prefix in territory.PREFIX.items():
        assert prefixes.get(kind) == prefix, kind
