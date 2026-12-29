# ADR 0003 — Trois couches de contenu : statistique, histoire, connaissance

- Statut : accepté (proposition v2, 2026-12-28, corrigée après la revue indépendante `docs/05-revues/revue-du-plan.md`)
- Décideurs : porteur du projet ; rédigé avec l'appui d'agents de recherche et de revue

## Contexte
Le porteur veut couvrir tout le Congo : séries chiffrées, mais aussi histoire longue, conflits, gouvernements, religions, arts, musique, cuisine, philosophie, sciences et technologie. Ces contenus n'ont pas tous la forme d'une série, et l'histoire doit rester séparée des indicateurs actuels.

## Décision
Trois couches qui partagent le catalogue :
- **statistique** : cube agrégat × variable × dimensions × territoire × période (base physique `stats`, bases logiques thématiques) ;
- **histoire** : même cube, base séparée `histoire`, agrégats `is_historical = 1` (contrainte SQL dans les deux sens), réponses marquées « référence historique » ;
- **connaissance** : graphe d'entités, d'assertions et de bilans sourcés, aligné sur Wikidata (base `connaissance`).

Un nœud de la taxonomie peut relever de **plusieurs couches** (table `theme_layer`) : 16 thèmes sont « statistique + connaissance », d'autres « histoire + connaissance » (rapport 07).

## Conséquences
Un même domaine porte des séries et des entités (ex. conflits : séries UCDP dans `gouvernance`, conflits comme entités dans `connaissance`, bilans dans `estimate`). L'API et le front exposent la couche de chaque contenu.

## Sources
Rapports 05, 07 (§R1, §R10), 11, 12 ; revue du plan B3.
