# ADR 0009 — Pipeline ETL par étapes versionnées

- Statut : accepté (proposition v1, 2026-12-28)
- Décideurs : porteur du projet ; rédigé avec l'appui d'agents de recherche

## Contexte
Il faut reproduire n'importe quelle publication, et exécuter le même code en local et, plus tard, dans un Container Cloudflare.

## Décision
Étapes à la OWID : `snapshot` (fichier brut immuable, sha256, R2 `brut/`) → `meadow` (tableau brut lisible) → `garden` (harmonisation des territoires et des catégories, contrôles) → `publication` (SQL vers D1, Parquet/CSV vers R2, `data_release`). Python + uv ; cache local obligatoire ; aucun appel externe répété. Orchestration future : Cron + Workflows, Container Python piloté par Durable Object, tâches idempotentes.

## Conséquences
Le pipeline local actuel devient l'étape `snapshot` + adaptateurs. L'appel d'un Container depuis une étape de Workflow est à prototyper (non documenté).

## Sources
Rapport 01 §R9 ; rapport 02 §R6-R7. Voir `docs/01-etat-des-lieux/`.
