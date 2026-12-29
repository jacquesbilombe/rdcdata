# ADR 0002 — Langues du dépôt et des identifiants

- Statut : accepté (proposition v1, 2026-12-28)
- Décideurs : porteur du projet ; rédigé avec l'appui d'agents de recherche

## Contexte
Le public est francophone (RDC) ; les standards (SDMX, DCAT, schema.org) et les outils sont en anglais ; les URL publiques doivent être stables dans six langues.

## Décision
(1) Tout ce qui est rédigé dans le dépôt est en **français** : README, docs, ADR, commentaires, messages de commit, gabarits d'issues. (2) Les **identifiants techniques** (tables et colonnes SQL, code, chemins et champs de l'API) sont en **anglais**, alignés sur SDMX/DCAT. (3) Les **identifiants de contenu** (slugs de thèmes, codes d'agrégats, noms des bases thématiques) sont en **français ASCII** et immuables ; les URL publiques gardent ces slugs dans toutes les langues (une URL ne change pas avec la langue d'affichage).

## Conséquences
Un contributeur lit la doc en français et le code avec un vocabulaire standard. Les libellés traduits vivent dans la table `translation`, jamais dans les identifiants.

## Sources
Rapport 07 §R2 ; rapport 01 §R3. Voir `docs/01-etat-des-lieux/`.
