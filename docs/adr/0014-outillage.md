# ADR 0014 — Outillage : Wrangler v4, tests, CI sans secrets

- Statut : accepté (proposition v1, 2026-12-28)
- Décideurs : porteur du projet ; rédigé avec l'appui d'agents de recherche

## Contexte
La CLI `cf` 1.0 est GA depuis le 2026-12-08 mais ne convertit ni Workflows ni Containers et vise la production par défaut pour D1.

## Décision
Garder Wrangler v4 (`wrangler.jsonc`), réévaluer `cf` au T2 2027. Tests Python (pytest) pour l'ETL et le catalogue ; tests du Worker avec Vitest. CI GitHub Actions sans aucun secret Cloudflare : validation du catalogue, tests Python (dont l'application des sept schémas de migration dans SQLite), tests du Worker sur Miniflare (schémas catalogue, stats et connaissance), cohérence de `wrangler.jsonc`. Le déploiement sera un workflow séparé, manuel, soumis à approbation. Toute commande wrangler du dépôt passe `--local` explicitement.

## Conséquences
Aucun chemin automatique vers la production.

## Sources
Rapport 02 §R12-R14. Voir `docs/01-etat-des-lieux/`.
