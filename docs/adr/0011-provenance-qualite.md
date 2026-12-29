# ADR 0011 — Provenance et qualité

- Statut : accepté (proposition v2, 2026-12-28, corrigée après la revue indépendante `docs/05-revues/revue-du-plan.md`)
- Décideurs : porteur du projet ; rédigé avec l'appui d'agents de recherche et de revue

## Contexte
Un portail de référence doit prouver chaque chiffre et annoncer sa qualité.

## Décision
Chaîne PROV-O : `source_file` (sha256) → `etl_run` (commit git, empreinte de `uv.lock`, image) → `data_release` → `observation`. Statuts SDMX CL_OBS_STATUS v2.3 et CL_CONF_STATUS. Nature de la donnée par agrégat (officiel, enquête, modélisé, télédétection, calculé par rdcdata, référence historique) : une série n'a qu'une nature. Méthode versionnée (`method`) et **type d'incertitude** (`ref_uncertainty_type` : intervalle de confiance, de crédibilité, de prédiction, fourchette de la source, plage entre sources) déclarés par agrégat ; obligatoires pour les natures qui l'exigent (modélisé, télédétection, indice indirect) ; des bornes de types différents ne sont jamais additionnées. Contrôles automatiques bloquants (couverture, sommes, bornes) déclarés dans le YAML ; contrôles bloquants déclarés par agrégat (bloc `qualite` : couverture, sommes, doublons — implémentés) ; validation pandera dans l'ETL et Frictionless sur les paquets (**prévues**). Charte qualité en 8 engagements (**à rédiger**, phase 1).

## Conséquences
Toute divergence entre sources est affichée, pas arbitrée en silence (ex. population 2020 : 96,0 M Banque mondiale vs 103,2 M COD-PS).

## Sources
Rapport 06 §(b) ; rapport 09 §(c). Voir `docs/01-etat-des-lieux/`.
