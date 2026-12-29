# Catalogue déclaratif

Source de vérité des métadonnées (ADR 0008). Tout est validé par les JSON Schemas de [`schemas/`](schemas/) et par
les contrôles croisés de `etl/rdcdata_etl/catalog.py` (`npm run catalogue`). Les clés YAML sont en français ; le
pipeline les traduit vers les colonnes SQL (en anglais) dans `etl/rdcdata_etl/catalog.py`. Exception : les clés de
premier niveau de `vocabulaires.yml` sont les noms des tables `ref_*` (identifiants techniques, en anglais).

| Fichier | Contenu | Table(s) |
|---|---|---|
| `vocabulaires.yml` | vocabulaires contrôlés (natures, périodicités, types d'entités…), `OBS_STATUS`, `CONF_STATUS` | `ref_*`, `obs_status`, `conf_status` |
| `licences.yml` | licences (SPDX ou `LicenseRef-…`), redistribution, usage commercial | `licence` |
| `organisations.yml` | producteurs et diffuseurs | `organisation` |
| `sources.yml` | sources : citation, attribution, licence, nature, avertissements | `source` |
| `themes.yml` | taxonomie : domaines → thèmes → sous-thèmes, avec `meta` (nature, base, CSA, ODD, drapeaux) | `theme`, `theme_layer`, `theme_sdg`, `theme_csa` |
| `unites-mesure.yml` | unités de mesure `[id, libellé, symbole]` | `unit_of_measure` |
| `classifications.yml` | classifications → codelists versionnées → catégories | `classification`, `codelist`, `category` |
| `dimensions.yml` | rôle d'une classification dans un tableau | `dimension` |
| `variables.yml` | variables globales (identifiant entier stable) | `variable` |
| `operations.yml`, `methodes.yml` | opérations statistiques, méthodes versionnées | `operation`, `method` |
| `periodes.yml` | périodes historiques (EDTF) | `historical_period` |
| `territoire/niveaux.yml`, `territoire/decoupages.yml` | niveaux et versions de découpage | `territorial_level`, `division_version` |
| `territoire/unites-codab.csv` | **registre** des unités : identifiant interne ↔ P-code COD-AB 2026 et code GRID3 (généré, relu dans git) | `unit`, `unit_code`, `unit_name`, `unit_membership` |
| `plages-agregats.yml` | plage d'identifiants d'agrégats par domaine | — (contrôle) |
| `couverture.yml` | domaines demandés par le porteur → thèmes existants | — (contrôle CI) |
| `agregats/*.yml` | un agrégat par fichier : thèmes, sources, variables, dimensions, niveaux, extraction, qualité, notes | `aggregate*`, `note*` |
| `registre/series/<id>.csv` | **registre** des séries (identifiants globaux, ajout seul) | `series` |

`schemas/collections.schema.json` est prêt pour les collections (regroupements d'agrégats), qui n'ont pas encore de
fichier.

## Règles
- Un identifiant publié (agrégat, variable, série, unité) n'est **jamais** réutilisé ni renuméroté.
- Les registres (`territoire/unites-codab.csv`, `registre/series/`) sont écrits par l'ETL et relus en revue de code.
  Une unité ou une série nouvelle exige `npm run etl -- --registre` (sauf au premier chargement d'un agrégat) ;
  un doublon d'identifiant (après une fusion git, par exemple) arrête le pipeline. Ne jamais supprimer une ligne.
- Un agrégat historique (`historique: true`) va obligatoirement dans la base `histoire`, et inversement.
- Une nature « modélisée », « télédétection » ou « indice indirect » exige une méthode et un type d'incertitude.
- Les données elles-mêmes ne sont jamais dans le dépôt.
