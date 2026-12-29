<div align="center">

# rdcdata.org

**Les données de la République démocratique du Congo, ouvertes, sourcées et accessibles à tous.**

*Open, sourced and accessible data on the Democratic Republic of the Congo.*

[![Licence du code : Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSE)
[![Documentation : CC BY 4.0](https://img.shields.io/badge/docs-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/deed.fr)
[![CI](https://github.com/jacquesbilombe/rdcdata/actions/workflows/ci.yml/badge.svg)](https://github.com/jacquesbilombe/rdcdata/actions/workflows/ci.yml)
![Statut : en développement](https://img.shields.io/badge/statut-en%20d%C3%A9veloppement-orange.svg)

</div>

---

## Pourquoi rdcdata.org

Les chiffres sur le Congo existent, mais ils sont dispersés : rapports d'organisations internationales, annuaires en
PDF, jeux de données aux codes géographiques incompatibles, séries qui se contredisent sans que personne ne
l'explique. Le pays n'a pas de portail public de données ouvertes, et son dernier recensement date de 1984.

rdcdata.org veut devenir **le point de référence des données sur le Congo** : un seul endroit pour trouver,
comparer, comprendre et réutiliser les statistiques, la géographie, l'histoire et les savoirs du pays, en
**français, lingala, swahili et anglais**.

## Ce que le portail rassemble

| | Contenu | Exemples |
|---|---|---|
| **Statistiques** | séries chiffrées par province, territoire, sexe, âge, période | population, santé, éducation, économie, mines, énergie, agriculture, climat |
| **Histoire** | séries anciennes, toujours signalées comme *référence historique* et tenues à part | traites, recensements coloniaux, découpages administratifs successifs |
| **Connaissances** | fiches sourcées et reliées entre elles | langues, peuples et patrimoine, conflits et épidémies, gouvernements, élections, arts, musique, cuisine |

Le tout est organisé en 25 domaines et plus de 700 thèmes et sous-thèmes, du recensement à la philosophie,
de l'économie informelle à la diaspora.

## Nos principes

- **Chaque chiffre a une source.** Producteur, citation, licence, date de collecte et méthode accompagnent chaque
  valeur, sur le site comme dans l'API et les fichiers téléchargés.
- **Rien n'est effacé en silence.** Chaque publication est un millésime daté ; l'ancienne valeur d'une donnée
  corrigée est conservée, avec la date de sa révision.
- **Les écarts sont expliqués, pas cachés.** Quand deux sources divergent, les deux sont montrées et l'écart est
  documenté.
- **Les licences sont respectées.** Une donnée n'est redistribuée que si sa licence le permet.
- **Une charte éthique s'applique.** Aucun décompte ethnique ; aucune donnée sur des personnes privées ; pas de
  localisation fine d'événements sensibles récents. Voir la [charte](docs/adr/0016-charte-ethique.md).
- **Une initiative indépendante.** rdcdata.org rassemble, harmonise et cite ; il ne remplace pas la statistique
  officielle et ne se présente jamais comme telle ([positionnement](docs/adr/0017-positionnement-non-officiel.md)).

## Où en est le projet

> **Fondation terminée.** Le site n'est pas encore en ligne ; tout fonctionne aujourd'hui en environnement de
> développement.

Déjà en place :

- le **catalogue** : taxonomie complète, sources, licences, classifications, périodes historiques ;
- le **référentiel territorial** : pays, 26 provinces, 165 villes et territoires, 519 zones de santé et
  9 566 aires de santé, avec leurs codes COD-AB et ceux du ministère de la Santé ;
- un **pipeline de données** qui télécharge, contrôle, versionne et publie ;
- une **API publique v1** et ses tests ;
- les premiers jeux de données : population par province, sexe et âge ; indicateurs nationaux de démographie,
  de santé, de pauvreté et d'économie.

Prochaine étape : une première version publique avec une trentaine d'indicateurs par province, l'axe historique et
les premières fiches de connaissances. Le chemin est découpé en étapes, chacune avec ses conditions de sortie,
dans la [feuille de route](docs/03-feuille-de-route.md).

## Comment c'est construit

```
 sources ouvertes         pipeline (Python)               Cloudflare                      public
 ────────────────    ───────────────────────────    ────────────────────────────    ────────────────
 OCHA / HDX          téléchargement unique         R2 : fichiers bruts et          site web
 Banque mondiale ──▶ contrôles de qualité     ──▶       exports (Parquet, CSV) ──▶  API /v1
 annuaires…          millésimes et révisions       D1 : catalogue, statistiques,   fichiers ouverts
                                                         histoire, connaissances
```

Le catalogue est entièrement **déclaratif** : ajouter un tableau, c'est décrire en YAML sa source, ses variables et
ses catégories, puis laisser le pipeline faire le reste. Les choix d'architecture sont expliqués et justifiés dans
22 [décisions d'architecture](docs/adr/).

## Pour les développeurs

Prérequis : Node.js 24+ et [uv](https://docs.astral.sh/uv/) (Python 3.12).

```bash
npm install
npm run db:migrate     # crée les bases locales
npm run etl            # récupère les sources (une seule fois, mises en cache), contrôle et charge
npm run dev            # API sur http://127.0.0.1:8787
```

Quelques requêtes :

```
GET /v1/themes?level=1                                   domaines de la taxonomie
GET /v1/aggregates?theme=population                      tableaux d'un domaine
GET /v1/aggregates/1001/data?SEXE=F&level=ADM1           population féminine par province
GET /v1/aggregates/1001/data?format=csv                  le même tableau en CSV
GET /v1/territories/resolve?system=pcode_v01&code=CD10   retrouver une province par son ancien code
```

Référence : [API](docs/02-architecture/api.md) · [pipeline](docs/02-architecture/pipeline-etl.md) ·
[modèle de données](docs/02-architecture/modele-de-donnees.md) · [catalogue](catalog/README.md) ·
[toute la documentation](docs/README.md).

| Dossier | Rôle |
|---|---|
| [`catalog/`](catalog/) | catalogue déclaratif (YAML validés par JSON Schema) |
| [`db/`](db/) | schémas des bases et topologie |
| [`etl/`](etl/) | pipeline de données |
| [`apps/api/`](apps/api/) | API publique |
| [`apps/web/`](apps/web/) | site public (à venir) |
| [`docs/`](docs/) | études préalables, architecture, décisions, feuille de route |

## Contribuer

Les contributions sont les bienvenues, en particulier pour :

- **signaler une source** de données sur le Congo ([formulaire](https://github.com/jacquesbilombe/rdcdata/issues/new?template=nouvelle-source.yml)) ;
- **signaler une erreur** dans une donnée ([formulaire](https://github.com/jacquesbilombe/rdcdata/issues/new?template=erreur-donnee.yml)) ;
- **traduire et relire** en lingala, swahili, kikongo ya leta ou tshiluba ;
- **améliorer le code** ou la documentation.

Lisez d'abord le [guide de contribution](CONTRIBUTING.md). Le projet est rédigé en français.

## Citer

Pour citer le projet, voir [`CITATION.cff`](CITATION.cff). Pour une donnée, citez aussi sa source d'origine,
indiquée sur chaque série.

## Licences

- **Code** : [Apache-2.0](LICENSE).
- **Documentation** : [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).
- **Données** : chaque jeu de données conserve la licence de sa source, indiquée dans le catalogue et dans chaque
  réponse de l'API.
