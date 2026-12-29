# ADR 0004 — Modèle statistique : SIDRA par la forme, SDMX par la rigueur, OWID par le pipeline

- Statut : accepté (proposition v2, 2026-12-28, corrigée après la revue indépendante `docs/05-revues/revue-du-plan.md`)
- Décideurs : porteur du projet ; rédigé avec l'appui d'agents de recherche et de revue

## Contexte
Le schéma du prototype (indicateur, pcode, période, valeur) ne sait pas représenter les classifications, les révisions ni les statuts d'observation. Il faut accueillir tout agrégat futur sans migration.

## Décision
1. **Agrégat** (`aggregate`) : identifiant entier stable par plages de domaine (URL `/agregats/{id}`), base logique (`db_name`, seule source de vérité), nature, méthode, type d'incertitude, périodicité.
2. **Variables** globales réutilisables (unité, multiplicateur, décimales, additivité) ; une variable peut être **codée** (`value_codelist_id`) : sa valeur va dans `observation.value_code` (phase IPC, régime politique).
3. **Classification → codelist versionnée → catégorie** (codes SDMX `_T`, `_Z`, `_U`). Une catégorie peut pointer vers une entité de la connaissance (candidat → personne).
4. **Dimension = rôle d'une classification** (SDMX) : `aggregate_dimension(position, dimension_id, codelist_id)`. Une même classification sert plusieurs fois (`PAYS_ORIGINE`, `PAYS_DESTINATION`). Une codelist peut être territoriale (codes = identifiants d'unités).
5. **Série** = agrégat × variable × combinaison de catégories ; clé canonique `SEXE=F|AGE=Y0T4` par ordre de position. **Identifiant global** `aggregate_id × 10 000 000 + n`, alloué par l'ETL, jamais réutilisé (contrainte SQL).
6. **Observation** = (série, unité, période) → valeur ou code, valeur publiée, OBS_STATUS (+ drapeaux secondaires), CONF_STATUS, bornes, millésime, provenance.
7. **Grammaire des périodes** fermée, validée en CI : `AAAA`, `AAAA-Sn`, `AAAA-Qn`, `AAAA-MM`, `AAAA-Wnn` (semaine ISO), `AAAA-MM-JJ`, intervalle ISO `début/fin` ; base `histoire` : sous-ensemble EDTF (`1890~`, `1780/1789`). Colonnes dérivées `period_start`/`period_end` en **années décimales astronomiques** pour le tri et les plages (y compris avant notre ère).
8. Les totaux sont stockés tels que publiés, jamais recalculés en silence ; les écarts font l'objet d'une note.
9. Taxonomie : trois niveaux au plus (domaine, thème, sous-thème) ; un besoin plus fin passe par les dimensions.

## Conséquences
Un nouvel agrégat = un YAML + un adaptateur ETL. Une ligne de marché, un port ou un pays partenaire s'exprime sans migration (ADR 0005). Le prototype est migré : COD-PS devient l'agrégat 1001.

## Sources
Rapport 01 §R1-R7 ; SDMX 3.0 ; revue du plan I2, I3, I6, I8, I9.
