# ADR 0006 — Topologie des bases D1, de R2 et des environnements

- Statut : accepté (proposition v2, 2026-12-28, corrigée après la revue indépendante `docs/05-revues/revue-du-plan.md`)
- Décideurs : porteur du projet ; rédigé avec l'appui d'agents de recherche et de revue

## Contexte
D1 plafonne à 10 Go par base, ne joint pas entre bases, autorise 6 connexions simultanées par invocation, refuse les résultats > 50 Mo depuis le 2026-11-04, et applique toujours les clés étrangères. Le MVP vise ~30 indicateurs ; le rapport 07 estime 65 à 100 millions d'observations par base de 10 Go.

## Décision
1. **Bases logiques et physiques** séparées. `aggregate.db_name` et `theme.db_name` désignent une base **logique** (12 thématiques : `agriculture`, `commerce`, `culture`, `economie`, `education`, `environnement`, `gouvernance`, `infrastructures`, `population`, `ressources`, `sante`, `social` ; plus `histoire`). Le mappage logique → physique est dans `db/databases.json`, source unique dont dérivent `wrangler.jsonc`, l'ETL et le Worker.
2. **Quatre bases physiques au départ** : `catalogue`, `stats` (toutes les bases logiques thématiques), `histoire`, `connaissance`. Les schémas `extraction`, `geo`, `recherche`, `admin` sont versionnés mais leurs bases ne sont créées qu'au besoin.
3. **Scinder** = déplacer des bases logiques vers une nouvelle base physique (copie des séries et observations, identifiants globaux inchangés) quand une base atteint les seuils de `vision.md` §5.
4. Nommage `rdcdata-<base>` (+ `-staging`/`-production` hors local), binding `DB_<BASE>`. Références inter-bases par identifiants stables ; longues listes en un seul paramètre JSON (`json_each`).
5. R2 : `rdcdata-brut` (privé, immuable) et `rdcdata-donnees` (public via domaine, r2.dev désactivé). KV : version de chaque base dans la clé de cache. Primaire `weur`.

## Conséquences
Une page province touche au plus 3 bases (catalogue, stats, connaissance). Huit bases physiques au plus par environnement à terme dans ce plan ; Workers Paid requis avant mise en ligne pour les autres produits (Containers, Workflows).

## Sources
Rapport 02 §2.1, §3 (R1-R5) ; rapport 07 §R5 ; doc D1 limits ; revue du plan I2, I14, M15.
