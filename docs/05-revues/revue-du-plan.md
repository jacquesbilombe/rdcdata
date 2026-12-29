# Revue indépendante du plan d'architecture (v1, 2026-12-28)

> Relecteur : agent de revue indépendant. Périmètre : `docs/02-architecture/` (vision, modèle de données,
> taxonomie), `docs/adr/0001` à `0019`, `db/migrations/*/0001_init.sql`, `docs/03-feuille-de-route.md`,
> `docs/04-questions-ouvertes.md`, confrontés aux rapports `docs/01-etat-des-lieux/01` à `12` et à la
> documentation officielle de Cloudflare D1 (consultée le 2026-12-28).
> Aucun fichier n'a été modifié en dehors de celui-ci. Aucune commande `wrangler`, aucun accès distant.

## 0. Méthode et vérifications faites

1. Lecture intégrale des documents d'architecture, des 19 ADR et des 7 migrations ; lecture ciblée des sections
   « Recommandations » des 12 rapports.
2. Exécution de chaque migration dans SQLite 3.45.3 en mémoire (`python3`, `PRAGMA foreign_keys=ON`) : **les 7
   passent** (catalogue 40 tables, connaissance 10, extraction 7, stats 5, admin 3, geo 2, recherche 1 table FTS5
   + 6 tables internes). `PRAGMA foreign_key_check` vide.
3. Tests d'insertion ciblés (résultats cités dans les constats) : ordre de chargement sous clés étrangères,
   contraintes CHECK, index partiel, `json_each`, tri des bornes temporelles, unicité des dimensions.
4. Comparaison automatique de `docs/02-architecture/themes-v0.1.0.yml` avec le bloc YAML du rapport 07
   (lignes 407-1676).
5. Documentation Cloudflare lue : <https://developers.cloudflare.com/d1/sql-api/foreign-keys/>,
   <https://developers.cloudflare.com/d1/platform/limits/>, <https://developers.cloudflare.com/d1/sql-api/sql-statements/>,
   <https://developers.cloudflare.com/d1/best-practices/import-export-data/>, <https://developers.cloudflare.com/d1/sql-api/query-json/>.

Remarque : des fichiers (`CLAUDE.md`, `catalog/`, `.github/`) sont apparus pendant la revue ; les constats
d'absence portent sur l'état du dépôt au moment de la lecture.

### Bilan des vérifications techniques D1

| Point | Documentation officielle | Test local | Verdict |
|---|---|---|---|
| `WITHOUT ROWID` | Pas listé comme fonctionnalité ; seulement visible comme colonne `wr` de `PRAGMA table_list` (sql-statements) | OK | Probablement supporté, **non documenté explicitement** → à confirmer par `wrangler d1 migrations apply --local` puis en staging |
| Index partiel `CREATE UNIQUE INDEX … WHERE` | Seulement visible comme colonne `partial` de `PRAGMA index_list` | OK (`release_current` bloque bien un 2ᵉ millésime courant) | Même verdict |
| FTS5 + `tokenize = 'unicode61 remove_diacritics 2'` | FTS5 supporté ; options du tokeniseur non documentées ; « Export is not supported for … databases with virtual tables » | OK | Conforme ; l'isolement dans `recherche` est justifié |
| `json_each` | Supporté ; exemple officiel `IN (SELECT value FROM json_each(?2))` | OK | Conforme à l'ADR 0006 |
| Clés étrangères | « D1 enforces that foreign key constraints are valid within all queries and migrations » ; non désactivable ; `PRAGMA defer_foreign_keys` valable pour la transaction courante seulement | Échecs reproduits (constat I1) | **Impact non traité dans le plan** |
| Transactions | D1 « rejects SQL transaction control statements such as `BEGIN` » ; utiliser `batch()` | — | **« Bascule atomique » non conçue** (constat I1) |
| Limites | 100 paramètres liés, 100 Ko par instruction, 10 Go par base, résultat 50 Mo depuis le 2026-11-04, 30 s par requête, 6 connexions simultanées, 10 bases en Free | — | Chiffres de l'ADR 0006 et de `vision.md` §5 exacts |
| Mots réservés | — | Toutes les migrations passent | `key`, `action`, `text`, `date` sont acceptés (mots-clés de repli) ; voir M6 |
| Références à des tables définies plus loin | La page import/export conseille l'ordre des dépendances | Passe en SQLite | Voir M5 |

---

## 1. Constats BLOQUANTS

### B1 — La taxonomie de l'architecture est une version tronquée de celle du rapport 07

- `docs/02-architecture/themes-v0.1.0.yml` contient **24 domaines, 143 thèmes, 457 sous-thèmes**, alors que
  `vision.md:28-29`, `04-questions-ouvertes.md:12` et le rapport 07 (l. 19, 214) annoncent **25 / 158 / 528**.
- Manquent : tout le domaine **`pensee`** (philosophie, littérature et oralité, pensée politique) et 15 thèmes :
  `culture.musique`, `culture.cuisine-alimentation`, `culture.traditions`, `gouvernance.gouvernements-dirigeants`,
  `gouvernance.defense-securite` (armées), `gouvernance.relations-internationales`, `histoire.conflits-guerres`
  (guerres précoloniales, guerres mondiales, guerre froide, rébellions, 1996-2003), `histoire.epidemies-fleaux`,
  `histoire.economie-historique`, `science.savoirs-techniques`, `science.histoire-sciences`, `territoire.cartographie`,
  ainsi que des sous-thèmes (`changements-regime`, `coupures-internet`, `grandes-villes`, `ravageurs-maladies-cultures`…).
- Le champ **`nature`** (couche statistique / connaissance / histoire) a disparu de tous les nœuds, alors que
  l'ADR 0003 (l. 10) exige que « chaque nœud de la taxonomie déclare sa couche » et que `theme.layer` est `NOT NULL`.
- Conséquence : la quasi-totalité des domaines explicitement demandés par le porteur (conflits depuis le précolonial,
  fléaux, philosophie, musique, cuisine, gouvernements, armées, guerres mondiales, guerre froide, cartographie,
  technologie) **n'a pas de place dans le fichier présenté comme référence**, alors que le rapport 07 §R10 les couvrait.

**Correction** : remplacer le fichier par le bloc YAML complet du rapport 07 (l. 407-1676), le placer à l'endroit
prévu par l'ADR 0008 (`catalog/themes.yml`), et ajouter en CI le contrôle de couverture du rapport 07 §R10.1
(chaque domaine demandé → identifiant existant).

### B2 — Les axes d'extension sont figés par des CHECK : « tout agrégat futur sans migration » est faux

Plusieurs listes ouvertes par nature sont codées en `CHECK (… IN (…))`. En SQLite, modifier un CHECK impose de
**reconstruire la table** ; sous D1, avec clés étrangères toujours actives, cela exige `defer_foreign_keys` et
des précautions documentées (page foreign-keys : « test table rebuilds on a copy »). Démontré en local :

| Table.colonne (fichier:ligne) | Valeur nécessaire refusée | Besoin du porteur |
|---|---|---|
| `connaissance.entity.kind` (`connaissance/0001_init.sql:10-15`) | `espece` → *CHECK constraint failed* | faune (okapi, gorille), pathogènes, plantes cultivées |
| `catalogue.division_version.hierarchy` (`catalogue/0001_init.sql:265`) | `EDUC` → refusé | provinces éducationnelles (PROVED), diocèses, régions militaires, ressorts judiciaires |
| `catalogue.territorial_level.family` (l. 260) | `religieux` → refusé | idem |
| `catalogue.source.nature` (l. 67-70) | `surveillance` absent | rapport 09 rec. 10 (épidémies) et l. 25 |
| `catalogue.organisation.kind`, `source.source_type`, `operation.kind`, `territorial_event.kind`, `variable.value_type`, `aggregate.periodicity`, `note.kind`, `note_link.target_type`, `admin.task.kind`, `connaissance.media.kind`, `property.datatype` | — | toute nouvelle catégorie = migration lourde |

Le rapport 12 (l. 503, `type_entite`) proposait précisément une **table de référence** pour les types d'entités.

**Correction (avant tout chargement de données)** : remplacer chaque énumération ouverte par une table de
référence semée depuis le YAML (`entity_kind`, `hierarchy`, `territorial_family`, `data_nature`, `source_type`,
`organisation_kind`, `event_kind`, `task_kind`…) avec clé étrangère. Garder des CHECK uniquement pour les
ensembles réellement fermés (booléens, statuts de cycle de vie, `rank`). Ajouter à `data_nature` : `surveillance`.

### B3 — La table `theme` ne peut pas recevoir fidèlement la taxonomie

- Dans le rapport 07, `nature` est une **liste** : 15 thèmes `statistique + connaissance`, 10 `histoire +
  connaissance` (l. 214). `theme.layer` (`catalogue/0001_init.sql:40`) est une valeur unique : charger la taxonomie
  oblige à perdre une couche, ce qui contredit l'ADR 0003 (« un même domaine peut avoir des séries et des entités »).
- Le rapport 07 §R5.1 (l. 1769) et le YAML affectent 5 thèmes (`statistique.*`, `territoire.decoupage-administratif`)
  à la base **`catalogue`**, qui n'a pas de tables `series`/`observation` (le schéma `stats` n'est pas appliqué au
  catalogue, `modele-de-donnees.md:10-16`). Où vont l'indice SPI ou le nombre d'unités par niveau ?
- `theme.level IN (1,2,3)` interdit un 4ᵉ niveau ; acceptable, mais à écrire comme décision.

**Correction** : table `theme_layer(theme_id, layer)` (N:M) ; affecter les thèmes `statistique.*` à une base
statistique réelle (`gouvernance` ou `population`) ou appliquer aussi le schéma `stats` au catalogue ; documenter la
profondeur maximale.

---

## 2. Constats IMPORTANTS

### I1 — Chargement sous clés étrangères et atomicité : non conçus

- D1 applique toujours les clés étrangères (doc foreign-keys). Démontré : insérer une province avec son chef-lieu
  (`unit.seat_unit_id`, `catalogue/0001_init.sql:283`) avant la ville fille → *FOREIGN KEY constraint failed* ;
  idem pour un thème enfant avant son parent (l. 35), `theme.replaced_by`, `aggregate.replaced_by`,
  `variable.weight_variable_id`, `historical_period.parent_id`. Avec `PRAGMA defer_foreign_keys=ON` dans une même
  transaction, l'insertion passe. Or la doc précise que les PRAGMA « only apply to the current transaction », et
  rien n'indique qu'un fichier `d1 execute --file` est une seule transaction (la page import/export ne le dit pas).
- D1 refuse `BEGIN`/`COMMIT`. Le plan promet une « bascule atomique » (`stats/0001_init.sql:56`, ADR 0006) mais
  `load_state` ne fait que dater un chargement : pendant un rechargement, un lecteur hors cache voit un mélange
  d'ancien et de nouveau. Le rapport 02 R4 (l. 409) recommandait « une table de staging puis bascule atomique ».
- Le passage d'un millésime courant à un autre (`release_current`, l. 228) exige de remettre l'ancien à 0 avant
  de poser le nouveau : à faire dans un même `batch()`.

**Correction** : ADR « chargement » : (1) ordre topologique généré par l'ETL et `PRAGMA defer_foreign_keys = true`
en tête de chaque lot ; (2) chef-lieu posé en deuxième passe (`UPDATE`) ; (3) tables `observation_staging` /
`series_staging` puis bascule par un seul `batch()` (`INSERT … SELECT`, `DELETE`, mise à jour `load_state`) ; (4)
tester localement l'atomicité de `d1 execute --file` et l'interdire pour les rechargements partiels si elle n'est
pas garantie.

### I2 — Identifiants de série locaux à chaque base : références ambiguës et scission coûteuse

- `series.id INTEGER PRIMARY KEY` (`stats/0001_init.sql:9`) est attribué par chacune des 13 bases : le même
  `id = 42` existe dans `sante` et `economie`. Or `note_link.target_type = 'series'` (`catalogue/0001_init.sql:249`)
  vise un `target_id` sans base → ambigu.
- `vision.md:85` et l'ADR 0006 (l. 13) affirment que scinder une base « ne change que `theme.db_name` ». Faux :
  `aggregate.db_name` est copié (`catalogue/0001_init.sql:174`), les lignes doivent être déplacées et les `series.id`
  entreront en collision dans la base cible.

**Correction** : identifiant de série global et stable (ex. `aggregate_id * 1 000 000 + n`, alloué par l'ETL et
consigné dans R2), ou référence par `(aggregate_id, variable_id, key)` ; corriger la phrase de `vision.md` et de
l'ADR 0006 ; une seule source de vérité pour la base d'un agrégat (`aggregate.db_name`, le thème n'étant qu'un
défaut).

### I3 — Format des périodes incomplet (semaines, jours, dates incertaines) et non validé

`stats/0001_init.sql:28` et `modele-de-donnees.md:48` listent `AAAA`, `AAAA-Qn`, `AAAA-MM`, `AAAA-Sn`, `AAAA/AAAA`.
Pourtant `aggregate.periodicity` admet `W` et `D` (l. 177), le rapport 11 (l. 430) place les « cas hebdomadaires de
choléra » dans la base santé et le rapport 09 rec. 10 prévoit un tableau de bord par semaine. Rien pour les
semaines épidémiologiques (`AAAA-Wnn` SDMX), les jours (`AAAA-MM-JJ`), ni les périodes historiques approximatives
(« vers 1890 »). Le tri lexical des intervalles `2019/2023` mêlés aux années est faux pour les requêtes de plage.

**Correction** : grammaire de période fermée (SDMX : `AAAA`, `AAAA-Sn`, `AAAA-Qn`, `AAAA-MM`, `AAAA-Wnn`,
`AAAA-MM-JJ`, intervalles ISO) validée en CI ; colonnes dérivées `period_start`, `period_end` (dates) pour les
filtres ; pour la base `histoire`, autoriser un sous-ensemble EDTF avec bornes.

### I4 — Bornes temporelles en TEXT : tri faux avant l'an 1000 et avant notre ère

`catalogue.historical_period.start_min … end_max` (l. 354-355) et `connaissance.entity.start_min/end_max` (l. 20)
sont `TEXT`. Démontré : `ORDER BY start_min` donne `-0500, -3000, 0800, 1482, 800`. L'expansion bantoue, Ishango,
le royaume Kongo (XIVᵉ s.) sont donc mal ordonnés. Le rapport 05 (l. 411) prévoyait des **entiers** (année
astronomique, −999 = 1000 av. J.-C.).

**Correction** : `INTEGER` (année astronomique) ou `REAL` (année décimale) pour toutes les bornes dérivées, calculées
par l'ETL depuis l'EDTF ; test CI `start_min ≤ start_max ≤ end_min ≤ end_max`.

### I5 — « Rien n'est écrasé » n'est pas tenu

- `observation_revision` (`stats/0001_init.sql:44-54`) ne garde que `value` et `obs_status` : `published_value`,
  `obs_flags`, `conf_status`, bornes, `source_file_sha256`, `extraction_cell_id`, `comment` sont perdus. Une requête
  `?vintage=` (ADR 0007) ne restitue donc pas l'intervalle ni la provenance de l'époque.
- La disparition d'une observation dans un nouveau millésime n'est pas modélisée (pas de marqueur de suppression).
- La couche connaissance (`claim`, `entity`) n'a aucun historique : une assertion corrigée est écrasée.

**Correction** : `observation_revision` avec les mêmes colonnes qu'`observation` + `change_kind`
(`revision|suppression`) ; table `claim_revision` (ou `valid_from_release/valid_to_release`) dans `connaissance`.

### I6 — Une classification ne peut servir qu'une fois par agrégat : pas de matrices origine-destination

`aggregate_dimension` impose `UNIQUE (aggregate_id, classification_id)` (`catalogue/0001_init.sql:206`) et la clé
de série utilise l'identifiant de classification (`SEXE=F`). Démontré : une 2ᵉ dimension `PAYS` est refusée. Or la
migration interprovinciale (origine × destination), le commerce bilatéral (exportateur × partenaire), la diaspora
(pays de naissance × pays de résidence) et les réfugiés (pays d'origine × pays d'accueil) en ont besoin. De plus
`codelist.classification_id` est unique (l. 144) : il faudrait dupliquer M49 par rôle.

**Correction** : séparer le **concept de dimension** (rôle) de la classification, comme SDMX :
`aggregate_dimension(aggregate_id, position, dimension_id, classification_id, codelist_id)` avec
`UNIQUE(aggregate_id, dimension_id)` ; la clé de série utilise `dimension_id` (`PAYS_ORIGINE=…|PAYS_DEST=…`).
Prévoir une codelist « territoire » dérivée du référentiel pour une 2ᵉ dimension territoriale.

### I7 — Géographies hors RDC, historiques et ponctuelles sans convention

`observation.unit_id` doit être un `catalogue.unit` (`stats/0001_init.sql:27`), conçu comme une extension
territoriale congolaise (`cd.…`, `modele-de-donnees.md:62-65`). Rien n'est prévu pour : pays étrangers (diaspora,
réfugiés), régions historiques transfrontalières (royaume Kongo, côte de Loango, Cabinda), points (marchés, ports,
mines, stations). La « couverture de tout le Congo » historique déborde les frontières actuelles. Voir les cas (b)
et (d) au §4.

**Correction** : ADR « espaces de référence » : (1) unités étrangères sous préfixe ISO (`ao.cabinda`, `cg.loango`)
dans une hiérarchie `MONDE`/`HIST` ; (2) unités de type point (`kind = 'marche'|'port'|'site'`, géométrie point dans
R2) dans une hiérarchie dédiée, rattachées à l'unité administrative qui les contient ; (3) règle d'emploi : pays
partenaire = dimension, pas unité.

### I8 — Pas de valeur non numérique dans les observations

`variable.value_type` admet `texte` (`catalogue/0001_init.sql:130`) mais `observation.value` est `REAL` seulement
(`stats/0001_init.sql:29`). Phases IPC (1-5) par zone, régime politique par année, statut d'une zone de santé (en
épidémie / non) n'ont pas de colonne propre ; `published_value` serait détourné.

**Correction** : colonne `value_code TEXT` (code d'une codelist déclarée par la variable) ; retirer `texte` des types
ou l'accompagner d'une colonne dédiée.

### I9 — Incertitude et méthode non modélisées (rapport 09 rec. 4)

Le rapport 09 (l. 547) demandait `type_incertitude`, `methode_id`, `couverture_valide`, `annee_reference_modele`,
`recalage` et une table `methode`. Le plan n'a que `lower_bound`/`upper_bound` (`stats/0001_init.sql:34-35`) : on ne
sait pas si c'est un IC 95 %, un intervalle de crédibilité bayésien ou une plage entre sources (que le rapport 09
interdit de sommer, l. 341). L'ADR 0011 ne le mentionne pas.

**Correction** : table `method` (versionnée, références) au catalogue ; `aggregate.method_id`,
`variable.uncertainty_type` (ou `aggregate`), `confidence_level` ; contrôle CI : nature ∈ {modelise, indice_proxy,
mesure_teledetection} ⇒ type d'incertitude obligatoire.

### I10 — Couche connaissance appauvrie par rapport aux rapports 05, 11 et 12, sans justification

L'ADR 0018 regroupe tout dans `connaissance` (choix défendable) mais abandonne sans le dire :
- la table **`bilan`** du rapport 11 (l. 472-489, rec. 4 l. 668) : type d'intervalle (`IC95`, `fourchette_source`…),
  date d'arrêté, mesure distincte (morts au combat / décès excédentaires), `conteste_par`, au plus un bilan préféré
  avec justification ; `claim` (`connaissance/0001_init.sql:56-73`) accepte même un `value_number` seul, sans borne,
  contrairement à la règle « jamais un chiffre unique » (commentaire l. 54-55) ;
- `niveau_geo_min` par conflit ou épidémie (granularité maximale publiable, charte point 7) ;
- les **identifiants externes** (rapport 12, l. 557 : Glottolog, VIAF, MusicBrainz, UNESCO, GeoNames…) : seul
  `wikidata_qid` existe ;
- `source.perspective` (rapport 05, l. 393 ; charte point 12) et le drapeau **`pejoratif`** des exonymes
  (rapport 05, l. 471 ; rapport 12) ;
- pour `media` : `rights_statement`, `restriction_culturelle` (restes humains, objets sacrés), crédit, vérificateur
  (rapport 12, l. 588) ; `licence_id NOT NULL` (l. 95) force une licence fictive quand il n'y a qu'une mention de droits ;
- la licence des faits (CC0 ou CC BY, question ouverte 6) : aucune colonne ne permet de filtrer ce qui part vers Wikidata ;
- `entite_indicateur` (rapport 12, l. 572) : lien entité → agrégat ;
- le locator de citation (page, figure) du rapport 05.

**Correction** : ajouter ces colonnes/tables (migration additive, peu coûteuse aujourd'hui) et un paragraphe
« écarts par rapport aux rapports 05, 11, 12 » dans l'ADR 0018. Contrôles CI du rapport 12 R8 (l. 700).

### I11 — Contradiction « aucun chiffre produit par une IA » / saisie par agents

`vision.md:76` (principe 6) interdit tout chiffre produit par une IA, mais le rapport 11 rec. 3 (l. 664) prévoit que
« la saisie se fait par des agents » pour la table de faits d'avant 1946. Le schéma `connaissance` ne trace ni qui a
saisi (humain, agent, import Wikidata), ni qui a relu : `claim.status` ne suffit pas, et la revue n'existe que pour
l'extraction PDF.

**Correction** : préciser le principe (une IA peut transcrire une valeur depuis une source citée, jamais la produire)
et ajouter `entered_by`, `entry_method` (`humain|agent|import`), `reviewed_by`, `reviewed_at` sur `entity` et `claim` ;
publication interdite sans relecteur humain pour sensibilité ≥ `elevee`.

### I12 — L'API v1 ignore l'histoire et la connaissance

L'ADR 0019 (l. 10) ne liste que thèmes, agrégats, territoires, sources, licences, millésimes, périodes. Le rapport 05
(l. 499) exige un **espace de noms distinct** `/v1/histoire/…` avec `"statut": "reference_historique"` dans chaque
réponse ; le rapport 12 §3.2 R3.4 prévoit `/v1/connaissance/entites|relations`. L'ADR 0013 annonce pourtant des
pages histoire et connaissance.

**Correction** : compléter l'ADR 0019 (routes, champ de statut obligatoire, exports JSON Lines/N-Triples).

### I13 — Pas d'ADR pour la sécurité, les sauvegardes et l'exploitation

Les recommandations du rapport 02 R5 (Time Travel, export mensuel vers R2 hors heures de pointe : « A running export
will block other database requests ») et R11 (Access + vérification JWT, rate limiting, Turnstile, r2.dev désactivé)
ne figurent dans aucun ADR. `vision.md:81` annonce des seuils « surveillés dès le départ » sans mécanisme.

**Correction** : ADR 0020 « exploitation » (sauvegarde, restauration testée, surveillance des seuils, alertes) et ADR
0021 « sécurité » (Access, secrets, limitation de débit, journal d'audit, protection des relecteurs sur les sujets
sensibles).

### I14 — Treize bases statistiques dès le départ : coût réel sous-estimé

Le rapport 07 estime 65 à 100 millions d'observations par base de 10 Go (l. 1790) ; le MVP vise ~30 indicateurs.
Découper physiquement en 13 bases dès maintenant impose 19 bases × 3 environnements, 13 applications de la migration
`stats`, et une **fiche province** qui touche plus de 6 bases (limite de 6 connexions simultanées par invocation,
doc limits), donc un précalcul R2 obligatoire dès le MVP. La scission ultérieure n'étant pas gratuite (I2), le plan
cumule les coûts des deux options.

**Correction** : garder `db_name` comme **nom logique** et ajouter dans `db/databases.json` un mappage nom logique →
base physique ; démarrer avec peu de bases physiques (`stats`, `histoire`, `catalogue`, `connaissance`) ; scinder
selon les seuils de `vision.md` §5, une fois I2 corrigé.

### I15 — Identifiants territoriaux qui encodent la hiérarchie

`cd.<province>.<unité>` (`modele-de-donnees.md:62-65` ; exemple `cd.kinshasa.zs.barumbu`,
`catalogue/0001_init.sql:274`) fige le parent dans un identifiant déclaré immuable. Or la COD-AB 2026 a réattribué
des zones de santé (rapport 04 rec. 3) et les zones de santé ne s'emboîtent pas dans les territoires : un
identifiant mentira à vie après un transfert.

**Correction** : identifiants non hiérarchiques sous le pays (`cd.zs.barumbu`, `cd.ter.kasongo-lunda`), la hiérarchie
restant dans `unit_membership` ; règle de désambiguïsation des homonymes.

### I16 — Références à des fichiers inexistants et dépôt encore en portugais

- `modele-de-donnees.md:20` (`db/databases.json`), l. 39 (`catalog/README.md`), l. 93 (`npm run db:sync`),
  `CLAUDE.md` (`apps/api/`, `npm test`) : absents ou sans script correspondant au moment de la revue.
- L'ADR 0006 (l. 13) annonce « 20 bases par environnement » ; le décompte de la même ADR donne **19**.
- `README.md`, `wrangler.jsonc`, `package.json` sont en **portugais** et déclarent `rdcdata-health`/`rdcdata-economy`
  (noms anglais), contre l'ADR 0002 (dépôt en français, slugs de contenu français) et l'exigence d'un GitHub en
  français.

**Correction** : créer les fichiers annoncés ou marquer « à venir » ; corriger le décompte ; traduire README et
commentaires, renommer les bases dans la phase « prototype migré » de la feuille de route.

---

## 3. Constats MINEURS

- **M1** — `CHECK (is_historical = 0 OR db_name = 'histoire')` (`catalogue/0001_init.sql:186`) est à sens unique :
  un agrégat `is_historical = 0` est accepté dans `histoire` (démontré). `aggregate.nature` (l. 178) n'a aucun
  contrôle (`'nimporte quoi'` accepté). → `CHECK (is_historical = (db_name = 'histoire'))` et clé étrangère vers
  `data_nature` (B2).
- **M2** — `note_link` (l. 246-253) : la clé primaire empêche deux restrictions de période pour la même note et la
  même cible (démontré) ; pas de cible `observation`, pourtant prévue par le rapport 01 (`note_id`). → clé
  `INTEGER PRIMARY KEY` + index.
- **M3** — `unit_name`, `territorial_event_link`, `entity_name` n'ont pas de clé primaire : doublons acceptés
  (démontré pour `unit_name`). → clés naturelles ou `UNIQUE`.
- **M4** — `aggregate.theme_id` duplique `aggregate_theme(role='principal')` ; l'index unique partiel
  `un_principal` du rapport 07 R2 manque. → garder une seule source.
- **M5** — `aggregate_level` référence `territorial_level`/`division_version` définies plus bas ; `entity_name`
  référence `citation` définie plus bas. SQLite l'accepte, mais la doc D1 import/export conseille l'ordre des
  dépendances. → réordonner.
- **M6** — Colonnes `key` (`series`), `action`, `text`, `date` : mots-clés SQLite de repli, acceptés mais source
  d'erreurs. → `series_key`, `review_action`, `body`, `event_date`.
- **M7** — Collections transversales (rapport 07 §R3 : ODD, genre, PNSD, profils provinciaux) sans table. →
  `collection` + `collection_member`.
- **M8** — Clés YAML en français (`classe`, `usage_commercial`, `base_d1`, `libelles`) contre colonnes SQL en anglais
  (`licence_class`, `commercial_use`, `db_name`) : l'ADR 0002 ne tranche pas le cas du YAML. → documenter le mappage
  dans le JSON Schema.
- **M9** — FTS5 : conforme ; ajouter `tokenchars` pour l'apostrophe et le trait d'union, envisager `trigram` pour les
  fautes de frappe ; tester sur ln/sw (question ouverte 16).
- **M10** — `unit_code` sans `version` ni `updated` COD-AB (rapport 04 rec. 1).
- **M11** — Identifiants d'entités `personne.patrice-lumumba` : le type est figé dans l'identifiant ; règle
  d'homonymie absente.
- **M12** — Intégrité inter-bases non contrôlée (`observation.unit_id`, `release_id`, `claim.unit_id`,
  `entity_theme.theme_id`, `extracted_table.target_aggregate_id`). → contrôle d'orphelins en CI.
- **M13** — Traductions des descriptions d'entités dans `catalogue.translation` : une page entité doit ouvrir deux
  bases et le catalogue grossit de ~100 000 entités × 5 langues. → table de traduction locale à `connaissance`.
- **M14** — Élections : le rapport 11 rec. 7 (l. 675) exclut les résultats sous la province ; l'ADR 0016 n'en dit
  rien alors que la hiérarchie `ELECT` est prévue. → trancher dans l'ADR 0016.
- **M15** — À reporter (sur-ingénierie pour la phase 0) : provisionner `geo` (H3), `extraction` et `admin` avant les
  pilotes ; DOI ; `ktu`/`lua`. Garder les schémas versionnés, ne créer les bases qu'au besoin.
- **M16** — `admin.task.kind` sans `signalement`/`correction` alors que la charte (rapport 05, point 10) prévoit un
  formulaire public de signalement et un journal des corrections.

---

## 4. Test des six cas d'agrégats futurs

| Cas | Expression dans le modèle | Verdict |
|---|---|---|
| **(a)** Mortalité province × sexe × âge × cause CIM-11, annuelle | Agrégat dans `sante` ; dimensions `SEXE` (CL_SEX), `AGE` (codelist quinquennale), `CAUSE` (codelist CIM-11 MMS, hiérarchie par `parent_code`, licence CC BY-ND dans `codelist.licence_id`) ; variables `deces` (additive) et `taux_mortalite` (non additive) ; `unit_id` = provinces (`aggregate_level` ADM1, adm-2015) ; `period = 'AAAA'` ; clé `SEXE=F\|AGE=Y15T19\|CAUSE=1A00`. | **Rentre.** Réserves : libellés CIM-11 non traduisibles en ln/sw (CC BY-ND, rapport 07 R4) ; la plupart des chiffres seront modélisés (GBD/IHME, licence non commerciale) → nature `modelise` et type d'incertitude manquant (I9). |
| **(b)** Prix mensuels du manioc par marché | Faute d'unités ponctuelles : dimension `MARCHE` (codelist des marchés) + `PRODUIT` (CPC), `unit_id` = territoire ou province contenant le marché, `period = 'AAAA-MM'`, variable `prix_cdf_kg`. | **Rentre mal.** Le marché n'est pas une unité ; sa position n'est rattachée à rien (`geo.point_feature` n'est pas lié aux catégories) ; une hiérarchie « points » est refusée par le CHECK (B2). Corriger par I7. |
| **(c)** Résultats électoraux 2018 par circonscription | Unités de la hiérarchie `ELECT` (`division_version` `elect-2018`) ; dimension `CANDIDAT` (codelist par scrutin) ; variables `voix`, `inscrits`, `votants`, `sieges` (`CANDIDAT=_Z` pour inscrits/votants) ; stade provisoire/définitif = millésimes ; contestations dans `connaissance` (`claim` sur l'entité `election`). | **Rentre techniquement.** Manque le lien catégorie → entité `personne` (pas de colonne de référence dans `category`) ; conflit éditorial avec le rapport 11 rec. 7 (pas sous la province, M14). |
| **(d)** Navires négriers par port d'embarquement et décennie | Dimension `PORT` (codelist SlaveVoyages) ; `period = '1780/1789'` ; variable `voyages` ; nature `reference_historique` dans `histoire`. Mais `unit_id` ? Loango (Congo-Brazzaville), Cabinda, Ambriz (Angola) ne sont pas des unités `cd.…`. | **Ne rentre pas proprement** : aucune unité étrangère ou régionale historique (I7) ; mettre `unit_id = 'cd'` serait faux. Licence : estimations imputées NC (rapport 05, charte point 11). |
| **(e)** Bilan de la deuxième guerre du Congo, estimations concurrentes | `connaissance` : entité `conflit.deuxieme-guerre-du-congo` ; plusieurs `claim` de propriétés distinctes (`deces-exces`, `morts-violentes`) avec `value_lower/upper`, `method`, `citation_id`, `rank` ; IRC et HSR coexistent. | **Rentre partiellement** : pas de type d'intervalle, de date d'arrêté, de lien `conteste_par`, ni d'unicité du bilan préféré (I10). Dans `histoire` (schéma `stats`), deux estimations de la même série × unité × période ne coexistent que par deux agrégats ou une dimension `SOURCE`. |
| **(f)** Perte de couvert forestier par zone de santé, raster, avec incertitude | `environnement` ; `aggregate_level` (ZS, `sante-codab-2026`) ; variable `perte_couvert_arbore_ha` (additive) ; `period = 'AAAA'` ; `lower_bound/upper_bound` ; nature `mesure_teledetection` ; `etl_run_input` liste les tuiles Hansen. | **Rentre partiellement** : le type d'incertitude et la méthode (calcul zonal, seuil de couvert) n'ont pas de place (I9) ; `observation.source_file_sha256` ne peut citer qu'un fichier pour une valeur dérivée de plusieurs tuiles (acceptable via `etl_run_input`). |

---

## 5. Couverture des domaines demandés par le porteur

### 5.1 Absents du fichier d'architecture actuel (corrigé par B1)

Philosophie et pensée, littérature et oralité, musique, cuisine, traditions et cultures, gouvernements et dirigeants,
armées et défense, relations internationales, conflits armés depuis le précolonial, guerres mondiales, guerre froide,
rébellions et sécessions, changements de régime, épidémies et fléaux historiques, famines, économie historique
(monnaies, hyperinflation, économie coloniale), histoire minière, cartographie, savoirs techniques anciens, histoire
des sciences.

### 5.2 Sans place claire même dans la taxonomie complète du rapport 07

- **Frontières internationales et différends frontaliers** (Berlin 1885, conventions de limites, litiges avec
  l'Angola ou la Zambie) : rien de dédié (`cartographie` ne couvre que les cartes).
- **Archéologie** (Ishango, Sanga, Upemba) : seulement `peuplement-ancien` (le rapport 07 §R10.2 le reconnaît).
- **Jeux d'argent, drogues, économie illicite et contrebande** (hors minerais) : partiels ou absents.
- **Histoire sectorielle** : éducation et écoles missionnaires, transports (chemin de fer Matadi-Léopoldville,
  navigation fluviale), presse et médias, sport (Léopards 1974, TP Mazembe) : pas de nœud historique propre.
- **Climat et environnement historiques** (sécheresses, paléoclimat, évolution du couvert) : absents.
- **Démographie historique d'avant 1950** (estimations précoloniales et coloniales) : seulement via
  `statistiques-coloniales`.

### 5.3 Sans place dans le modèle de données (couche connaissance et territoire)

- Types d'entités manquants (`connaissance/0001_init.sql:10-15`) : espèce/taxon (faune, flore, pathogènes),
  élément géographique (fleuve, lac, montagne, volcan, forêt), aire protégée, maladie (distincte de l'épisode
  épidémique), monnaie, symbole national, infrastructure (Inga, chemins de fer, ports), gisement ou site minier,
  navire, texte juridique (loi, décret), compétition et club sportif, titre de presse ou média, dynastie. Un CHECK
  les bloque (B2).
- Hiérarchies territoriales manquantes : éducation (PROVED), religieuse (diocèses), militaire, judiciaire ; espaces
  étrangers et historiques transfrontaliers (I7).

---

## 6. Risques non traités

1. **Dépendance à une personne** et coûts récurrents (Workers Paid, temps de relecture humaine : 7 à 18
   jours-personne par annuaire selon l'ADR 0012) : aucun plan de financement ni de relève.
2. **Sécurité des relecteurs** sur les sujets sensibles (conflits de l'Est, élections) : la charte exige des
   relecteurs nommés ; l'incident du Kivu Security Tracker (ADR 0016) montre le risque. Ne publier que des rôles,
   jamais des noms, sans accord.
3. **Contamination de licences** dans la couche connaissance (faits CC0 vers Wikidata mêlés à des sources NC ou
   SA) : aucune colonne ne permet le filtrage (I10).
4. **Exports qui bloquent la base** (doc import/export) : la sauvegarde mensuelle doit être planifiée hors pointe (I13).
5. **Dérive des volumes de millésimes** : `observation_revision` grossit sans politique d'archivage en Parquet.
6. **Fonctionnalités non documentées utilisées dès la v1** (`WITHOUT ROWID`, index partiels côté D1 distant) :
   les valider en staging avant toute donnée réelle.

---

## 7. Ordre de correction proposé

1. B1, B2, B3 (taxonomie, énumérations, couches) : à faire **avant** le chargement de la taxonomie et du prototype.
2. I1, I2, I4, I6, I15 : modifient des clés et des identifiants, donc à faire avant toute publication.
3. I3, I5, I7, I8, I9, I10, I11 : migrations additives, à faire avant les premiers agrégats concernés.
4. I12, I13, I14, I16 et les mineurs : documentation et outillage, pendant la phase 0.
