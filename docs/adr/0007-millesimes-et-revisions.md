# ADR 0007 — Millésimes et révisions : rien n'est écrasé

- Statut : accepté (proposition v2, 2026-12-28, corrigée après la revue indépendante `docs/05-revues/revue-du-plan.md`)
- Décideurs : porteur du projet ; rédigé avec l'appui d'agents de recherche et de revue

## Contexte
Les sources révisent leurs chiffres et en retirent ; un portail de référence doit pouvoir dire ce qui était publié à une date donnée, y compris pour les assertions historiques.

## Décision
1. Chaque publication d'un agrégat crée un `data_release` (SemVer de la donnée, type initiale/révision/correction/restructuration, exécution ETL, export Parquet immuable dans R2, DOI plus tard), un seul courant par agrégat (index unique partiel).
2. `observation` garde la valeur courante ; toute valeur remplacée **ou supprimée** est copiée **en entier** (valeur, code, valeur publiée, statuts, bornes, provenance) dans `observation_revision` avec `change_kind` et le millésime qui l'a remplacée.
3. Dans la connaissance, toute modification d'une entité, d'une assertion ou d'un bilan copie l'ancienne ligne (JSON) dans `claim_revision`.
4. **Prévu** : l'API acceptera `?release=<millésime>` pour reconstituer un millésime passé. Le pipeline conserve déjà ce qu'il faut : chaque observation garde le millésime où sa valeur est apparue, et `observation_revision` les valeurs remplacées (question ouverte 25). Au-delà d'un seuil de taille, les révisions anciennes sont archivées en Parquet dans R2 (reconstructibles).

## Conséquences
La table chaude reste petite ; l'historique complet reste reconstructible depuis les Parquet de R2.

## Sources
Rapport 01 §R3 ; rapport 06 §R10 ; SDMX 3.0 versioning ; revue du plan I5.
