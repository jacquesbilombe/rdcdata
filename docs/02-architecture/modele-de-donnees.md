# Modèle de données (v2)

> Source de vérité : les migrations SQL de [`db/migrations/`](../../db/migrations/) et la topologie de
> [`db/databases.json`](../../db/databases.json). Ce document explique le *pourquoi* et la façon de s'en servir.
> Décisions : ADR [0004](../adr/0004-modele-statistique.md), [0005](../adr/0005-referentiel-territorial.md),
> [0006](../adr/0006-topologie-d1-r2.md), [0007](../adr/0007-millesimes-et-revisions.md),
> [0018](../adr/0018-histoire-et-connaissance.md), [0022](../adr/0022-chargement-des-donnees.md).
> v2 : corrigé après la [revue indépendante](../05-revues/revue-du-plan.md).

## 1. Schémas, bases physiques et bases logiques

| Schéma (dossier) | Base physique | Rôle |
|---|---|---|
| `catalogue` | `rdcdata-catalogue` | vocabulaires, référentiel, métadonnées (58 tables) |
| `stats` | `rdcdata-stats` | séries et observations des 12 bases **logiques** thématiques |
| `stats` | `rdcdata-histoire` | séries « référence historique » |
| `connaissance` | `rdcdata-connaissance` | entités, assertions, bilans, citations, médias |
| `extraction`, `geo`, `recherche`, `admin` | créées au besoin | PDF, H3, plein texte, back-office |

`aggregate.db_name` contient une base **logique** (`population`, `sante`, `economie`…). `db/databases.json`
la traduit en base physique. Scinder une base physique = déplacer des bases logiques ; les identifiants de
série sont globaux, donc rien d'autre ne change.

## 2. Vocabulaires ouverts

Toute liste susceptible de s'allonger (types d'organisation, natures de donnée, types d'unité, hiérarchies,
types d'entité, mesures de bilan…) est une table `ref_*` semée depuis
[`catalog/vocabulaires.yml`](../../catalog/vocabulaires.yml). Ajouter une valeur = une ligne de YAML.
Les `CHECK` ne servent qu'aux ensembles fermés (booléens, cycles de vie, classes de licence, couches). Quelques listes courtes et stables restent en `CHECK` parce que leur changement change aussi le code qui les lit : `unit_name.name_type`, `entity_name.name_type`, `classification.kind`, `correspondence.method`, `media.kind`, `aggregate_source.role` ; elles passeront en table `ref_*` dès qu'une valeur devra être ajoutée sans migration.

## 3. Couche statistique

```
theme ─< theme_layer                 classification ─< codelist ─< category ─(entity_id)→ connaissance
  │                                        │                 └─< category_map
  └─< aggregate_theme >─ aggregate ─< aggregate_dimension >─ dimension (rôle : SEXE, PAYS_ORIGINE…)
                          │  │  │   └─< aggregate_variable >─ variable ─ unit_of_measure
                          │  │  └─< aggregate_source >─ source ─ licence ; source ─< source_file
                          │  └─ method, ref_uncertainty_type, ref_data_nature
                          └─< data_release ─ etl_run ─< etl_run_input >─ source_file
   ─────────────────────────────── base stats / histoire ───────────────────────────────
   series (id global, aggregate_id, variable_id, series_key) ─< series_dimension
          └─< observation (unit_id, period) ── observation_staging ── observation_revision
```

- **Agrégat** : identifiant entier stable par plages de domaine (`catalog/README.md`), base logique, nature,
  méthode, type d'incertitude, périodicité. Thème principal unique (`aggregate_theme`, index partiel).
- **Variable** : mesure réutilisable ; une variable *codée* renvoie à une codelist et sa valeur va dans
  `observation.value_code`.
- **Dimension** : rôle d'une classification dans un tableau. `PAYS_ORIGINE` et `PAYS_DESTINATION` utilisent la
  même classification `PAYS`. Une codelist `is_territorial` a pour codes des identifiants d'unités.
- **Série** : identifiant global `aggregate_id × 10 000 000 + n` (contrainte SQL), clé `SEXE=F|AGE=Y0T4`.
- **Observation** : valeur courante, valeur publiée, statuts SDMX, bornes, millésime, provenance.
- **Périodes** : `AAAA`, `AAAA-Sn`, `AAAA-Qn`, `AAAA-MM`, `AAAA-Wnn`, `AAAA-MM-JJ`, intervalle `début/fin` ;
  EDTF restreint dans `histoire`. `period_start`/`period_end` en années décimales astronomiques.

### Exemples

| Cas | Expression |
|---|---|
| COD-PS 2020 (agrégat 1001) | dimensions `SEXE` × `AGE` ; 26 provinces ; période `2020` ; nature `estimation_internationale` ; totaux gardés tels que publiés + note |
| Mortalité province × sexe × âge × cause | dimensions `SEXE`, `AGE`, `CAUSE` (codelist CIM-11) ; nature `modelise` ⇒ type d'incertitude obligatoire |
| Prix mensuels du manioc par marché | unités `cd.marche.*` (hiérarchie POINTS) ; dimension `PRODUIT` ; période `AAAA-MM` |
| Résultats électoraux 2018 | unités provinciales (charte éthique) ; dimension `CANDIDAT` (catégories liées aux entités `personne`) ; contestations dans la connaissance |
| Navires négriers par port et décennie | base `histoire` ; unités `ao.hist.cabinda`, `cg.hist.loango` (hiérarchie HIST) ; période `1780/1789` |
| Diaspora par pays de résidence | unité `cd` ; dimension `PAYS_RESIDENCE` (codelist territoriale M49) |
| Perte de couvert forestier par zone de santé | unités `cd.zs.*` ; nature `mesure_teledetection` ; méthode `zonal-hansen@1` ; bornes + `intervalle_confiance` |

## 4. Référentiel territorial

`unit` (identifiant interne **non hiérarchique**, type ouvert, géométrie polygone, point ou ligne)
─< `unit_code` (système, code, dates, version de la source) ; ─< `unit_name` (langue, type, péjoratif, dates) ;
─< `unit_membership` (découpage, niveau, parent) ; `territorial_event` ─< `territorial_event_unit` (avant/après) ;
`correspondence` (passages pondérés).

Identifiants : `<ISO alpha-2>.<préfixe du type>.<slug>` (préfixe : `ref_unit_kind.id_prefix`, vérifié par un test) — `cd`, `cd.prov.kinshasa`, `cd.adm2.kasongo-lunda` (ville ou territoire : la COD-AB ne dit pas lequel), `cd.zs.barumbu`,
`cd.marche.gambela`, `ao.hist.cabinda`. Le préfixe vient de `ref_unit_kind.id_prefix`. Homonymes : `-2`, `-3`.
**On ne résout jamais un code sans son système.**

## 5. Couches histoire et connaissance

- `histoire` = schéma `stats` ; `CHECK (is_historical = (db_name = 'histoire'))` dans le catalogue.
- `catalogue.historical_period` = axe des périodes (EDTF + bornes en années décimales).
- `connaissance` : `entity`, `entity_identifier`, `entity_name`, `property`, `claim`, **`estimate`** (bilans en
  fourchette, un seul préféré justifié), `claim_revision`, `citation` (CSL-JSON, perspective), `media`,
  `historical_place` → `place_current_unit`, `entity_theme`, `entity_period`, `entity_aggregate`, `translation`.
- Toute saisie est tracée (`entered_by`, `entry_method`) ; « relu » et « publié » exigent `reviewed_by`.

## 6. Provenance, millésimes et chargement

`observation.release_id` → `data_release` → `etl_run` (commit, `uv.lock`) → `etl_run_input` → `source_file`
(sha256, clé R2) → `source` → `licence`. Chargement par fichiers SQL ordonnés, `PRAGMA defer_foreign_keys`,
chef-lieu en seconde passe (**prévu** : la COD-AB ne fournit pas les chefs-lieux), bascule d'un millésime depuis `observation_staging`, millésime rendu courant en dernier (ADR 0022 §3).
Toute valeur remplacée ou supprimée est copiée en entier dans `observation_revision`.

### Tables de service
- `operation` : opération statistique (enquête, recensement, compilation) dont relève un agrégat ;
  `release_calendar` : dates de diffusion prévues ; `aggregate_level` : niveaux territoriaux et découpage d'un agrégat.
- `collection` / `collection_member` : regroupements éditoriaux d'agrégats ou de thèmes (pas encore utilisés).
- `theme_sdg`, `theme_csa` : rattachement des thèmes aux cibles ODD et à la classification CSA 2.0.
- `obs_status`, `conf_status` : codes SDMX avec leur priorité (le statut le plus prioritaire va dans
  `observation.obs_status`, les autres dans `obs_flags`).
- `load_state`, `aggregate_state` (bases d'observations) : dernière exécution chargée et millésime chargé par agrégat ;
  le pipeline les compare au catalogue pour détecter une base en retard.
- `glossary` : glossaire statistique multilingue.

## 7. Traductions

Textes canoniques en français. Autres langues : `catalogue.translation` pour les métadonnées,
`connaissance.translation` pour les entités ; statut de relecture et empreinte du texte français.

## 8. Règles d'évolution

- Une migration ne supprime jamais une colonne utilisée par l'API publique sans ADR.
- Les identifiants publiés (agrégat, variable, catégorie, dimension, thème, unité, entité, série) ne sont jamais
  réutilisés.
- Ajouter une valeur de vocabulaire : `catalog/vocabulaires.yml`. Ajouter une base logique : `db/databases.json`.
- Intégrité inter-bases (unités, millésimes, thèmes cités depuis d'autres bases) : contrôle d'orphelins **à faire (phase 1)**. Aujourd'hui, l'ETL ne publie que des unités résolues par le référentiel et l'API refuse les catégories inconnues.
