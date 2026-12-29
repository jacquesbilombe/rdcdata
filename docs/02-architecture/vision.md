# Vision et architecture cible de rdcdata.org

> Statut : **proposition v2 (2026-12-28)**, issue de l'état des lieux (`docs/01-etat-des-lieux/`, rapports 01 à 12)
> et corrigée après la revue indépendante (`docs/05-revues/revue-du-plan.md`, suites dans `reponse-revue-du-plan.md`).
> Chaque décision structurante est tracée dans un ADR (`docs/adr/`). Ce document est la porte d'entrée.

## 1. Mission

Devenir **la référence centralisée des données sur le Congo** (RDC) : statistiques, géographie, histoire,
culture et savoirs, en français, anglais, lingala, swahili, kikongo ya leta et tshiluba.

rdcdata **agrège, harmonise, documente et cite** ; il **n'est pas une autorité statistique**
(ordonnance-loi n° 26/015 : l'INS est l'« Autorité statistique principale »). Chaque chiffre renvoie à sa
source, avec sa licence, sa date et sa méthode. Voir [ADR 0017](../adr/0017-positionnement-non-officiel.md).

Pourquoi maintenant : score SPI de la RDC 46,3/100 (lisibilité machine 0,081 ; licence claire 0,081),
aucun portail gouvernemental de données ouvertes, dernier recensement en 1984, RGPH-2 annoncé pour 2027
(rapport 08).

## 2. Trois couches de contenu

| Couche | Contenu | Forme | Stockage | ADR |
|---|---|---|---|---|
| **Statistique** | séries chiffrées : population, santé, économie, mines, climat… | cube SIDRA/SDMX : agrégat × variable × classifications × territoire × période | D1 `stats` (bases logiques thématiques) | [0004](../adr/0004-modele-statistique.md) |
| **Histoire** | séries « référence historique » (traite, recensements coloniaux, 1984…) | même cube, **base séparée** `histoire`, drapeau obligatoire | D1 `histoire` | [0018](../adr/0018-histoire-et-connaissance.md) |
| **Connaissance** | personnes, œuvres, peuples (patrimoine), langues, conflits, épidémies, gouvernements, élections, traditions, plats, techniques, espèces, éléments géographiques, événements, lieux historiques | graphe d'entités, d'assertions et de bilans sourcés, aligné sur Wikidata (QID) | D1 `connaissance` | [0018](../adr/0018-histoire-et-connaissance.md) |

Les trois couches partagent le **catalogue** (taxonomie, sources, licences, territoire, périodes,
traductions). La taxonomie v0.2.0 (25 domaines, 164 thèmes, 550 sous-thèmes) rattache chaque nœud à une ou
plusieurs couches : [`catalog/themes.yml`](../../catalog/themes.yml) (rapport 07, complété après la revue).

## 3. Composants

```
                 SOURCES : INS (PDF) · HDX · Banque mondiale · DHS · WorldPop/GRID3 · UCDP · OMS · FAO …
                    │
 (1) COLLECTE       │  Cron → Workflow « collecte-<source> » : découvrir → télécharger
                    ▼
 R2 rdcdata-brut    snapshot immuable, clé = brut/<source>/<AAAA-MM-JJ>/<sha256>.<ext>   (privé)
                    │
 (2) TRANSFORMATION │  ETL Python (local aujourd'hui ; Container plus tard) :
                    │  snapshot → meadow (tableau brut) → garden (harmonisé, contrôlé) → publication
                    │  PDF : double extraction + revue humaine (Workflow waitForEvent)   [ADR 0012]
                    ▼
 R2 rdcdata-donnees Parquet par millésime, exports CSV + datapackage.json, géométries, PMTiles
                    │
 (3) CHARGEMENT     │  SQL par lots (≤ 100 Ko/instruction) → D1 ; une « release » par agrégat
                    ▼
 D1  catalogue ─────────── vocabulaires, métadonnées, taxonomie, codelists, territoire versionné,
                           périodes, sources, licences, méthodes, provenance, millésimes, traductions
     stats ─────────────── series + observation (+ révisions) des 12 bases LOGIQUES thématiques
                           [population, sante, economie…] — scindée selon les seuils du §5
     histoire ──────────── séries « référence historique » (même schéma, base séparée)
     connaissance ──────── graphe : entity / claim / estimate / citation / media
   (plus tard, à la demande)
     extraction ────────── documents, pages, tableaux, cellules, revues (pilote PDF)
     geo ───────────────── pavage H3 des unités (rés. 5-7, 8 pour les villes)
     recherche ─────────── index FTS5 multilingue (reconstructible)
     admin ─────────────── file éditoriale, relecteurs, journal d'audit
 KV  rdcdata-config        version courante par base (clé de cache), drapeaux
                    │
 (4) API            │  Worker rdcdata-api (api.rdcdata.org) : /v1/…  KV → cache edge versionné → D1
                    ▼
 (5) FRONT          Worker rdcdata-web (rdcdata.org) : Astro + Static Assets, 6 langues, ≤ 100 Ko/page
     ADMIN          Worker rdcdata-admin derrière Cloudflare Access (revue des extractions, traductions)
     TUILES         Worker PMTiles sur R2 (tuiles.rdcdata.org)
```

Plateforme : 100 % Cloudflare, **Workers Paid** requis avant toute mise en ligne (Containers, Workflows, Access).
Quatre bases physiques au départ (`catalogue`, `stats`, `histoire`, `connaissance`) ; mappage logique → physique
dans [`db/databases.json`](../../db/databases.json).
Environnements `dev` (local), `staging`, `production` ([ADR 0006](../adr/0006-topologie-d1-r2.md)).

## 4. Principes non négociables

1. **Provenance de bout en bout** : observation → millésime → exécution ETL (commit git) → fichier source (sha256) → source → licence ([ADR 0011](../adr/0011-provenance-qualite.md)).
2. **Rien n'est écrasé** : une révision ou une suppression copie la ligne complète dans l'historique ; idem pour les assertions de la connaissance ([ADR 0007](../adr/0007-millesimes-et-revisions.md)).
3. **Les codes externes ne sont jamais des clés** : les unités territoriales ont un identifiant interne stable ; P-codes, ISO, HASC, codes INS sont des codes datés ([ADR 0005](../adr/0005-referentiel-territorial.md)).
4. **La licence décide** de ce qui est ingéré, affiché, téléchargé et exposé par API ([ADR 0010](../adr/0010-licences.md)).
5. **Aucun décompte ethnique**, aucune donnée nominative privée, aucune géolocalisation fine d'événements sensibles récents ([ADR 0016](../adr/0016-charte-ethique.md)).
6. **Une IA peut transcrire, jamais produire** : un agent peut saisir une valeur depuis une source citée, mais il ne calcule ni n'invente aucun chiffre ; toute valeur extraite ou saisie par un agent est relue par un humain nommé avant publication, et la saisie est tracée (`entered_by`, `entry_method`, `reviewed_by`) ([ADR 0012](../adr/0012-extraction-documentaire.md), [ADR 0018](../adr/0018-histoire-et-connaissance.md)).
7. **Local d'abord** : rien en production Cloudflare sans approbation explicite ; appels externes minimaux avec cache.
8. **Métadonnées en tant que code** : le catalogue YAML versionné dans git est la source de vérité ([ADR 0008](../adr/0008-catalogue-declaratif.md)).
9. **Léger et accessible** : ≤ 100 Ko par page sans carte, WCAG 2.2 AA, rendu serveur ([ADR 0013](../adr/0013-front.md)).

## 5. Seuils de bascule (surveillés dès le départ)

| Indicateur | Seuil | Action |
|---|---|---|
| Taille d'une base D1 | 5 Go (alerte) / 8 Go | scinder : déplacer des bases logiques vers une nouvelle base physique (`db/databases.json`) ; les identifiants de série étant globaux, rien d'autre ne change ([ADR 0006](../adr/0006-topologie-d1-r2.md)) ; ou archiver en Parquet |
| Résultat d'une requête | > 10 Mo | pagination ; > 50 Mo = échec → export précalculé R2 |
| Bases ouvertes par requête API | > 6 | profil précalculé dans R2 |
| Données fines (aire de santé, SH6, événements, rasters) | — | R2 Parquet, jamais D1 ; Basin (Iceberg) en phase 2 |

Mécanisme de surveillance : [ADR 0020](../adr/0020-exploitation-sauvegardes.md). Détails et sources : rapport 02 §3, rapport 07 §R5.

## 6. Où trouver quoi

- Modèle de données complet : [`modele-de-donnees.md`](modele-de-donnees.md)
- Décisions : [`../adr/`](../adr/)
- Feuille de route : [`../03-feuille-de-route.md`](../03-feuille-de-route.md)
- Questions à trancher par des humains : [`../04-questions-ouvertes.md`](../04-questions-ouvertes.md)
- État des lieux (sources, preuves) : [`../01-etat-des-lieux/`](../01-etat-des-lieux/)
