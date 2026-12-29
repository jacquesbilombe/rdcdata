# ADR 0008 — Catalogue déclaratif YAML (« métadonnées en tant que code »)

- Statut : accepté (proposition v1, 2026-12-28)
- Décideurs : porteur du projet ; rédigé avec l'appui d'agents de recherche

## Contexte
Des centaines d'agrégats et de sources vont s'ajouter. Les métadonnées doivent être relues en PR, validées automatiquement et générer les exports standard.

## Décision
`catalog/` contient des YAML validés par JSON Schema en CI : vocabulaires (`vocabulaires.yml`), licences, organisations, thèmes (taxonomie v0.2.0), sources, opérations, unités de mesure, variables, classifications, périodes historiques, niveaux et découpages territoriaux, agrégats (avec bloc `extraction` déclaratif et contrôles `qualite`). L'ETL compile le catalogue en SQL pour la base `catalogue` ; il générera aussi schema.org `Dataset`, DCAT 3 et `datapackage.json`.

## Conséquences
Les clés YAML sont en français (lisibles par les contributeurs) ; le mappage vers les colonnes SQL en anglais est fait table par table dans `etl/rdcdata_etl/catalog.py` (`catalogue_rows`, `aggregate_rows`) ; `catalog/README.md` donne la correspondance fichier → tables. Ajouter un agrégat = une PR sur un YAML. Les identifiants publiés (agrégat, variable, catégorie, thème) ne sont jamais réutilisés.

## Sources
Rapport 01 §R6, §R10 ; OWID ETL ; DCAT 3 ; Frictionless v2. Voir `docs/01-etat-des-lieux/`.
