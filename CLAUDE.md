# Consignes pour les agents (Claude Code et autres)

## Règles absolues
- **Rien en production Cloudflare sans accord explicite du porteur.** Toute commande `wrangler` passe `--local`.
  Jamais `--remote`, jamais `deploy` (le script npm `deploy` est volontairement bloqué).
- **Appels aux API externes minimaux** : pas de boucle, pas de requête répétée ; passer par le cache
  (`data/cache/`, module `etl/rdcdata_etl/cache.py`).
- **Documentation officielle d'abord** (Cloudflare, HDX, Banque mondiale, SDMX…) ; ne tester que ce qu'elle ne
  couvre pas. Citer l'URL dans la doc ou l'ADR.
- **Tout le dépôt est en français** : docs, commentaires, messages de commit, gabarits. Identifiants techniques
  (SQL, code, API) en anglais ; slugs de contenu en français (ADR 0002).
- **Charte éthique** (ADR 0016) : aucun décompte ethnique ; pas de personnes privées ; pas de géolocalisation fine
  d'événements sensibles récents.

## Où trouver quoi
- Architecture : `docs/02-architecture/vision.md` ; modèle : `docs/02-architecture/modele-de-donnees.md`
- Décisions : `docs/adr/` (ajouter un ADR pour toute décision structurante)
- Schémas D1 : `db/migrations/<schéma>/` ; liste des bases : `db/databases.json`
- Catalogue déclaratif : `catalog/` (YAML validés par JSON Schema, voir `catalog/README.md`)
- Pipeline : `docs/02-architecture/pipeline-etl.md` ; API : `docs/02-architecture/api.md`
- ETL Python : `etl/` (uv) ; API : `apps/api/` ; front : `apps/web/` (pas encore développé)

## Commandes
- `npm run catalogue` — valider le catalogue
- `npm run etl` / `npm run etl:dry` — pipeline local ; `npm run etl -- --registre` pour ajouter des unités ou des séries aux registres
- `npm run db:sync` / `npm run db:check` — régénérer / vérifier `wrangler.jsonc` depuis `db/databases.json` (ne jamais l'éditer à la main)
- `npm run db:migrate` — migrations sur les bases D1 locales
- `npm run dev` — API locale (`wrangler dev --local`)
- `npm test` — tests du Worker ; `npm run test:py` — tests Python ; `npm run typecheck`
- `uv run --project etl rdcdata-etl fixtures-api` — régénérer le jeu de données des tests de l'API
