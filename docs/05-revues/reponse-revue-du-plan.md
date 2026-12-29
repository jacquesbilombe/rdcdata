# Suites données à la revue du plan (2026-12-28)

Chaque constat de [`revue-du-plan.md`](revue-du-plan.md) et ce qui a été fait. « Implémentation » = traité
dans le code de la fondation (ETL, CI), pas seulement dans la documentation.

| Constat | Suite |
|---|---|
| **B1** taxonomie tronquée | `catalog/themes.yml` v0.2.0 reprend le YAML complet du rapport 07 (25/158/528) et ajoute 6 thèmes manquants (frontières, économie illicite, archéologie, démographie historique, histoires sectorielles, climat historique) → 25/164/550 ; l'ancien fichier est supprimé. Contrôle de couverture en CI (implémentation). |
| **B2** CHECK sur des listes ouvertes | 13 tables `ref_*` dans le catalogue, 4 dans la connaissance, 1 dans l'admin, semées depuis `catalog/vocabulaires.yml` ; CHECK réservés aux ensembles fermés. `surveillance` ajouté aux natures. |
| **B3** `theme.layer` unique ; thèmes vers `catalogue` | Table `theme_layer` (N:M) ; `base_d1: catalogue` remplacé par la base logique `gouvernance` ; profondeur de 3 niveaux écrite dans l'ADR 0004. |
| **I1** chargement sous clés étrangères | ADR 0022 ; test local : fichier atomique, `defer_foreign_keys` effectif ; `observation_staging` ; vérification remote en staging (question ouverte). |
| **I2** identifiants de série locaux | Identifiant global `aggregate_id × 10 000 000 + n` avec contrainte SQL ; `aggregate.db_name` seule source de vérité ; ADR 0006 et `vision.md` corrigés. |
| **I3** périodes | Grammaire fermée (semaine, jour, intervalles, EDTF restreint en histoire) + `period_start`/`period_end` (ADR 0004). Implémenté (`etl/rdcdata_etl/periods.py`) : la CI teste la grammaire et les EDTF de `periodes.yml` ; les périodes des observations sont validées à chaque exécution du pipeline, que la CI ne lance pas. |
| **I4** bornes en TEXT | Années décimales astronomiques (`REAL`) + CHECK d'ordre. |
| **I5** révisions partielles | `observation_revision` complète + `change_kind` ; `claim_revision` dans la connaissance (ADR 0007). |
| **I6** origine × destination | Table `dimension` (rôle) ; `aggregate_dimension.dimension_id` ; codelists territoriales. |
| **I7** espaces hors RDC et points | ADR 0005 : préfixes ISO, hiérarchies MONDE, HIST, POINTS ; `unit.geometry_type` ; pays partenaire = dimension. |
| **I8** valeurs non numériques | `variable.value_codelist_id` + `observation.value_code` ; type `texte` remplacé par `code`. |
| **I9** incertitude et méthode | Table `method`, `aggregate.method_id`, `uncertainty_type`, `confidence_level` ; `ref_data_nature.requires_uncertainty` (contrôle CI). |
| **I10** connaissance appauvrie | Table `estimate` (bilans), `entity_identifier`, `entity.min_geo_level`, `citation.perspective`, `entity_name.pejorative`, droits des médias, `claim.export_cc0`, `entity_aggregate`, locator ; écarts assumés écrits dans l'ADR 0018. |
| **I11** IA / saisie par agents | Principe 6 reformulé (« une IA peut transcrire, jamais produire ») ; `entered_by`, `entry_method`, `reviewed_by` + CHECK. |
| **I12** API sans histoire ni connaissance | ADR 0019 : `/v1/history/…` (statut obligatoire), `/v1/knowledge/…`. |
| **I13** sécurité, sauvegardes | ADR 0020 (exploitation) et 0021 (sécurité). |
| **I14** treize bases d'emblée | Bases logiques / physiques (`db/databases.json`) : 4 bases physiques au départ. |
| **I15** identifiants hiérarchiques | Identifiants non hiérarchiques `<iso>.<préfixe>.<slug>` (ADR 0005). |
| **I16** fichiers absents, portugais | `db/databases.json` créé ; décompte corrigé ; traduction du README, de la config et des commentaires dans la phase d'implémentation. |
| M1 | `CHECK (is_historical = (db_name = 'histoire'))` ; nature en clé étrangère. |
| M2 | `note_link.id` + index ; cible `observation`. |
| M3 | Clés primaires sur `unit_name`, `entity_name` ; `territorial_event_unit` remplace `territorial_event_link`. |
| M4 | `aggregate.theme_id` supprimé ; index unique partiel sur le thème principal. |
| M5 | Tables réordonnées selon les dépendances. |
| M6 | `series_key`, `review_action`, `body`, `event_date`. |
| M7 | `collection` + `collection_member`. |
| M8 | Mappage YAML (français) → SQL (anglais) documenté dans `catalog/README.md` (implémentation). |
| M9 | Question ouverte (tokeniseur, apostrophe, trait d'union). |
| M10 | `unit_code.source_version`. |
| M11 | Identifiant d'entité sans type, homonymes `-2`. |
| M12 | Contrôle d'orphelins inter-bases : **à faire (phase 1)** ; il demande les bases chargées, que la CI n'a pas. |
| M13 | `translation` locale à la connaissance. |
| M14 | ADR 0016 point 4 + question ouverte. |
| M15 | Bases `extraction`, `geo`, `recherche`, `admin` inactives (`active: false`). |
| M16 | `ref_task_kind` avec `signalement` et `correction`. |
| §5.2 couverture | Frontières, archéologie, histoires sectorielles, climat historique, démographie historique, économie illicite ajoutés à la taxonomie ; 45 types d'entités (espèce, élément géographique, maladie, monnaie, infrastructure, gisement, navire, texte juridique, compétition, club, média, dynastie…). |
| §6 risques | Financement et relève : question ouverte ; sécurité des relecteurs : ADR 0016 et 0021 ; contamination de licences : `claim.export_cc0` ; exports bloquants : ADR 0020 ; volume des révisions : archivage Parquet (ADR 0007) ; fonctionnalités non documentées : vérification en staging. |
