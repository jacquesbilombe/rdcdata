# ADR 0018 — Bases histoire et connaissance

- Statut : accepté (proposition v2, 2026-12-28, corrigée après la revue indépendante `docs/05-revues/revue-du-plan.md`)
- Décideurs : porteur du projet ; rédigé avec l'appui d'agents de recherche et de revue

## Contexte
L'histoire longue (traites, colonisation, guerres, régimes) et les savoirs (arts, musique, cuisine, pensée, sciences) mélangent chiffres, entités et récits, avec des dates incertaines, des sources concurrentes et des bilans contestés.

## Décision
1. Séries historiques chiffrées dans `histoire` (schéma `stats`, contrainte `is_historical = (db_name = 'histoire')`).
2. Base `connaissance` : `entity` (types ouverts `ref_entity_kind`, identifiant = slug sans type), `entity_identifier` (Glottolog, VIAF, MusicBrainz, UNESCO, GeoNames…), `entity_name` (endonymes, exonymes, drapeau péjoratif), `property`, `claim` (valeurs concurrentes conservées, rang, locator de citation, drapeau d'export CC0), **`estimate`** (bilans : fourchette obligatoire, type d'intervalle, date d'arrêté, méthode, citation obligatoire, contestation, au plus un bilan préféré justifié par entité × mesure × territoire), `citation` CSL-JSON avec perspective, `media` (hébergé seulement si CC0 ou domaine public ; restriction culturelle), `historical_place` → unités actuelles, `entity_aggregate` (lien vers les séries), `translation` locale.
3. **Traçabilité de la saisie** : `entered_by`, `entry_method` (humain, agent, import), `reviewed_by`, `reviewed_at` sur entités, assertions et bilans ; statut « relu » ou « publié » impossible sans relecteur (contrainte SQL). Un agent peut transcrire une valeur depuis une source citée, jamais la produire.
4. Dates en EDTF avec bornes dérivées en années décimales astronomiques. Axe des périodes dans `catalogue.historical_period`.
5. Alignement Wikidata par QID sans dépendance d'exécution : copie locale dans R2, synchronisation par lots, propositions soumises à la file éditoriale ; le site n'interroge jamais Wikidata à l'affichage.

**Écarts assumés par rapport aux rapports 05, 11 et 12** : une seule base `connaissance` au lieu de bases `history`/`gouvernance` séparées (rapport 11) — conflits, mandats, gouvernements, élections et missions de paix y sont des types d'entités et des assertions ; la table `bilan` du rapport 11 devient `estimate` ; la proposition d'une base de sources commune (rapport 12) est couverte par `citation` et `catalogue.source`.

## Conséquences
Les contenus passent par la revue (brouillon → relu → publié). Les contrôles CI du rapport 12 (R8) s'appliquent : QID unique, pas de média hébergé hors CC0, pas d'assertion sans citation au statut publié.

## Sources
Rapports 05, 11, 12 ; revue du plan I10, I11.
