# ADR 0019 — API publique v1

- Statut : accepté (proposition v2, 2026-12-28, corrigée après la revue indépendante `docs/05-revues/revue-du-plan.md`)
- Décideurs : porteur du projet ; rédigé avec l'appui d'agents de recherche et de revue

## Contexte
Il faut une API stable, documentée et cacheable, utilisable par les développeurs, les médias et le front, qui expose les trois couches sans les confondre.

## Décision
REST JSON sous `/v1/`, chemins et champs en anglais (ADR 0002), décrite en OpenAPI.
- Statistique : `/v1/themes`, `/v1/aggregates[/{id}[/data]]` (filtres variable × territoire × période × catégories, sélection libre dans le tableau, vues plate et cube), `/v1/territories[/{id}]` (`?system=` obligatoire pour résoudre un code), `/v1/sources`, `/v1/licences`, `/v1/releases/{id}`, `/v1/periods`.
- Histoire : `/v1/history/aggregates[/{id}[/data]]` ; chaque réponse porte `"status": "historical_reference"`.
- Connaissance : `/v1/knowledge/entities[/{id}]`, `/v1/knowledge/entities/{id}/claims`, `/v1/knowledge/entities/{id}/estimates` ; seuls les contenus au statut « publié ».
- Exports : CSV + `datapackage.json`, Parquet ; JSON Lines pour la connaissance ; SDMX-CSV en phase 2.
- Chaque réponse de données porte licences et attribution (JSON) ; le CSV les rattache par des en-têtes `Link` (`describedby`, `license`) ; cache edge avec clé versionnée (KV, à la mise en ligne).

## Conséquences
Une source dont la licence n'autorise que le lien ou aucune redistribution (`redistribution` = `link_only` ou `none`) n'est pas exposée en masse : `/data` et `/files` répondent 403. Les granularités bornées par la charte éthique (`entity.min_geo_level`) sont appliquées côté serveur.

## Sources
Rapport 01 §R8 ; rapport 02 §R1 ; rapport 05 ; rapport 12 §3.2 ; revue du plan I12.
