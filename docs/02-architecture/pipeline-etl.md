# Pipeline ETL — fonctionnement

Décisions : [ADR 0008](../adr/0008-catalogue-declaratif.md) (catalogue), [ADR 0009](../adr/0009-pipeline-etl.md)
(étapes), [ADR 0007](../adr/0007-millesimes-et-revisions.md) (millésimes),
[ADR 0022](../adr/0022-chargement-des-donnees.md) (chargement). Code : [`etl/rdcdata_etl/`](../../etl/rdcdata_etl/).

## Étapes d'une exécution (`npm run etl`)

1. **Catalogue** — chargement des YAML de `catalog/`, validation JSON Schema puis références croisées
   (`catalog.validate`) : licences, organisations, thèmes, plages d'identifiants, couverture des domaines,
   cohérence dimension ↔ codelist, catégories citées par l'extraction. Une erreur arrête tout.
2. **Référentiel territorial** — lecture de la COD-AB ; chaque unité est retrouvée dans le registre
   `catalog/territoire/unites-codab.csv` par son P-code actuel. Un P-code connu dont le nom ou le type a changé
   arrête l'exécution (un code réattribué ne doit jamais être rattaché en silence). Une unité nouvelle n'est
   ajoutée qu'avec `--registre`, et le registre modifié se relit dans git. Seules les colonnes fournies par la
   COD-AB sont réécrites (le chef-lieu, la géométrie publiée et les dates posées ailleurs sont conservés) ; une
   nouvelle version de la COD-AB ferme la ligne précédente de chaque P-code.
3. **Sources et contrôles** — chaque agrégat déclare un adaptateur (`hdx.cod_ps`, `banque_mondiale.wdi`) et un
   pivot déclaratif (colonne ou indicateur → variable + catégories). Les identifiants de séries viennent du
   registre `catalog/registre/series/` (ajout seul) ; une série nouvelle exige `--registre`, sauf au premier
   chargement de l'agrégat, et un identifiant en double arrête tout. Contrôles bloquants du bloc `qualite` : couverture complète
   du niveau attendu, sommes des catégories vs total avec tolérance déclarée, absence de doublons.
4. **Publication** — empreinte du contenu (SHA-256 des observations triées) comparée aux millésimes du catalogue
   et au millésime chargé dans la base cible (`aggregate_state`) :
   - même contenu, déjà courant et chargé → **inchangé**, rien n'est réécrit ;
   - même contenu mais base cible en retard (exécution interrompue, base recréée) → **reprise** du millésime
     existant, sans en créer un autre ;
   - contenu nouveau → nouveau millésime (`1.0.0` initial, puis la plus grande version existante + 0.1.0).
     Une version publiée n'est jamais réécrite (`INSERT` simple).

   Ordre d'exécution (ADR 0022 §3) : enregistrement de l'exécution dans `etl_run` (`en_cours`) ; `catalogue.sql`
   (métadonnées, territoire, provenance, nouveaux millésimes **non courants**) ; un fichier par base d'observations
   (préparation dans `observation_staging`, puis bascule : une valeur inchangée garde le millésime où elle est
   apparue, les valeurs révisées ou supprimées sont archivées dans `observation_revision`) ; objets R2 (exports
   Parquet, CSV et `datapackage.json` du millésime, fichiers bruts sous `brut/<source>/<date>/<sha256>`) ; enfin
   `finalisation.sql` rend les millésimes courants. Un échec avant la finalisation laisse le millésime précédent
   courant.
5. **Résumé** — millésimes, contrôles, nombre d'objets R2. L'exécution est enregistrée dans `etl_run`
   (`en_cours` → `succes` ou `echec`) avec le commit git et l'empreinte du `uv.lock`.

`--dry-run` écrit SQL et exports dans `data/out/dry-run/`, lit les bases locales si elles existent pour annoncer
les bons millésimes, et ne modifie ni D1, ni R2, ni les registres versionnés.

Pas encore produits : les millésimes de type « correction » et « restructuration », et les versions majeures
(changement de structure d'un agrégat) prévus par l'ADR 0007.

## Règles
- **Local uniquement** : `load.wrangler()` refuse toute commande sans `--local` ou avec `--remote`.
- **Appels externes minimaux** : `cache.fetch` télécharge chaque URL une seule fois (`data/cache/`) ; aucune
  nouvelle tentative automatique ; `--refresh` pour retélécharger. La Banque mondiale est interrogée en deux appels
  pour tous les indicateurs (données + noms en français), et une réponse déjà en cache pour le même ensemble de
  codes est réutilisée quel que soit l'ordre.
- **Atomicité** : chaque fichier SQL commence par `PRAGMA defer_foreign_keys = true;`. En local, un fichier en échec
  est annulé en entier (testé le 2026-12-28) ; le comportement distant reste à vérifier en staging
  (`docs/04-questions-ouvertes.md`).
- **Limites D1** : instructions découpées sous 100 Ko (`sql.MAX_STATEMENT_BYTES`).

## Ajouter un agrégat
1. Choisir un identifiant libre dans la plage du domaine (`catalog/plages-agregats.yml`).
2. Déclarer au besoin unités de mesure, classifications/codelists, dimensions, variables, source.
3. Écrire `catalog/agregats/<id>-<slug>.yml` (modèle : `1001-cod-ps-population-provinces.yml`).
4. Si la source est nouvelle, écrire un adaptateur dans `etl/rdcdata_etl/sources/` et l'enregistrer dans
   `build.Builder.ADAPTERS`.
5. `npm run catalogue`, puis `npm run etl:dry`, puis `npm run etl` (premier chargement : séries enregistrées
   automatiquement). Commiter le YAML et le registre des séries.
