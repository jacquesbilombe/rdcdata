"""Lecture des états de suivi budgétaire (charges transférées) : mots positionnés construits à la main."""

import pytest

from rdcdata_etl.sources import budget


def mot(texte, x0, top, largeur=None):
    largeur = largeur if largeur is not None else 5.5 * len(texte)
    return {"text": texte, "x0": x0, "x1": x0 + largeur, "top": top, "bottom": top + 8}


def montant(valeur, x0, top):
    """« 1 234 567 » en groupes séparés d'une espace de 2,3 pt, comme dans les PDF."""
    out, x = [], x0
    for g in f"{valeur:,}".split(","):
        out.append(mot(g, x, top, 5.5 * len(g)))
        x += 5.5 * len(g) + 2.3
    return out


def page(lignes, titre="EXÉCUTION AU 31/12/2024"):
    mots = [mot(t, 120 + 40 * i, 20) for i, t in enumerate(titre.split())]
    mots += [mot("Provinces", 110, 40), mot("Crédits", 330, 40), mot("Votés", 371, 40),
             mot("Engagements", 480, 40), mot("Paiements", 640, 40)]
    for i, (lib, valeurs) in enumerate(lignes):
        y = 60 + 15 * i
        mots += [mot(w, 50 + 45 * j, y) for j, w in enumerate(lib.split())]
        for v, x in zip(valeurs, (330, 480, 640)):
            if v is not None:
                mots += montant(v, x, y + 0.7)   # décalage vertical comme dans les PDF
    return mots


def test_lecture_et_controle_des_totaux():
    e = budget.analyser([page([
        ("BAS UELE", (297_145_382_384, 80_587_340_784, 75_000_000_000)),
        ("VILLE-PROVINCE DE KINSHASA", (1_488_120_730_376, 942_993_009_359, None)),
        ("TOTAL GENERAL", (1_785_266_112_760, 1_023_580_350_143, 75_000_000_000)),
    ])])
    assert e.periode == "2024-12"
    assert e.lignes["BAS UELE"] == {"credits_votes": 297_145_382_384, "engagements": 80_587_340_784,
                                    "paiements": 75_000_000_000}
    assert "paiements" not in e.lignes["VILLE-PROVINCE DE KINSHASA"]    # cellule vide
    assert e.total["engagements"] == 1_023_580_350_143


def test_total_faux_bloquant():
    with pytest.raises(budget.LectureError, match="TOTAL GENERAL"):
        budget.analyser([page([("BAS UELE", (10, 20, 30)), ("TOTAL GENERAL", (10, 21, 30_000))])])


def test_montants_colles():
    # 2026 : « 1 454 109 250 833 1 090 581 938 125 » avec un écart de 1,6 pt entre les deux montants
    mots = montant(1_454_109_250_833, 330, 60)
    x = mots[-1]["x1"] + 1.6
    mots += montant(1_090_581_938_125, x, 60)
    assert [v for _, _, v in budget._montants(mots)] == [1_454_109_250_833, 1_090_581_938_125]


def test_titre_absent():
    with pytest.raises(budget.LectureError, match="titre"):
        budget.analyser([page([("TOTAL GENERAL", (1, 1, 1))], titre="SITUATION")])


def test_normaliser():
    assert budget.normaliser("Kasaï-Oriental") == budget.normaliser("KASAI ORIENTAL") == "KASAI ORIENTAL"
