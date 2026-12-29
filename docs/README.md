# Documentation de rdcdata.org

| Dossier / fichier | Contenu |
|---|---|
| [`01-etat-des-lieux/`](01-etat-des-lieux/) | 12 rapports de recherche (preuves, sources officielles citées) |
| [`02-architecture/vision.md`](02-architecture/vision.md) | mission, trois couches, composants Cloudflare, principes |
| [`02-architecture/modele-de-donnees.md`](02-architecture/modele-de-donnees.md) | modèle de données (source de vérité : `db/migrations/`) |
| [`02-architecture/pipeline-etl.md`](02-architecture/pipeline-etl.md) | fonctionnement du pipeline, ajout d'un agrégat |
| [`02-architecture/api.md`](02-architecture/api.md) | référence de l'API v1 |
| [`../catalog/README.md`](../catalog/README.md) | fichiers du catalogue et règles |
| [`../catalog/themes.yml`](../catalog/themes.yml) | taxonomie v0.2.0 : 25 domaines, 164 thèmes, 550 sous-thèmes |
| [`adr/`](adr/) | décisions d'architecture (ADR) |
| [`03-feuille-de-route.md`](03-feuille-de-route.md) | plan par étapes (E0 à E10) : entrées, livrables, portes de sortie, calendrier |
| [`04-questions-ouvertes.md`](04-questions-ouvertes.md) | décisions humaines en attente |
| [`05-revues/`](05-revues/) | revues indépendantes : plan, puis code et documentation de la fondation |

## Rapports de l'état des lieux

1. [Modèles statistiques](01-etat-des-lieux/01-modeles-statistiques.md) — portails statistiques nationaux et internationaux, SDMX, OWID
2. [Plateforme Cloudflare](01-etat-des-lieux/02-plateforme-cloudflare.md) — D1, R2, Workers, Workflows, Containers
3. [Sources de données](01-etat-des-lieux/03-sources-de-donnees.md) — 55 sources, 30 indicateurs proposés (31 retenus, ADR 0023 et 0025)
4. [Géographie et territoire](01-etat-des-lieux/04-geographie-territoire.md) — P-codes, découpages 1885-2015
5. [Histoire, langues, éthique](01-etat-des-lieux/05-histoire-langues-ethique.md)
6. [Gouvernance, juridique, UX](01-etat-des-lieux/06-gouvernance-juridique-ux.md)
7. [Taxonomie et classifications](01-etat-des-lieux/07-taxonomie-classifications.md)
8. [Écosystème et positionnement](01-etat-des-lieux/08-ecosysteme-positionnement.md)
9. [Données alternatives et géospatiales](01-etat-des-lieux/09-donnees-alternatives-geospatiales.md)
10. [Extraction documentaire et IA](01-etat-des-lieux/10-extraction-documentaire-ia.md)
11. [Conflits, pouvoirs, épidémies](01-etat-des-lieux/11-conflits-pouvoirs-epidemies.md)
12. [Culture, arts, religions, peuples, sciences](01-etat-des-lieux/12-culture-arts-religions.md)
13. [Sources publiques congolaises : accès et réutilisation sans entité](01-etat-des-lieux/13-sources-publiques-congolaises.md)

Guides : [export mensuel des données de la BCC](06-guides/export-mensuel-bcc.md).

Conventions des rapports : **[confirmé]** (documentation officielle lue), **[extrait]**, **[source secondaire]**,
**[non vérifié]**. Un rapport est une photographie datée ; les décisions vivent dans les ADR.
