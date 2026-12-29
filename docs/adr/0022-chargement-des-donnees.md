# ADR 0022 — Chargement des données sous clés étrangères et atomicité

- Statut : accepté (proposition v2, 2026-12-28, corrigée après la revue indépendante `docs/05-revues/revue-du-plan.md`)
- Décideurs : porteur du projet ; rédigé avec l'appui d'agents de recherche et de revue

## Contexte
D1 applique toujours les clés étrangères et refuse `BEGIN`/`COMMIT` ; seul `PRAGMA defer_foreign_keys` (valable pour la transaction courante) et les lots (`batch()`) sont disponibles. Test local du 2026-12-28 (wrangler 4.177, `d1 execute --local --file`) : un fichier qui échoue au milieu est annulé en entier (0 ligne écrite), et `PRAGMA defer_foreign_keys = true` en tête de fichier permet d'insérer un enfant avant son parent.

## Décision
1. L'ETL génère les fichiers SQL **dans l'ordre topologique** des dépendances (vocabulaires → licences → organisations → thèmes parents puis enfants → … → agrégats) et commence chaque fichier par `PRAGMA defer_foreign_keys = true;`.
2. Les références circulaires (chef-lieu d'une province) sont posées en **seconde passe** (`UPDATE unit SET seat_unit_id = …`). **Prévu** : la COD-AB ne fournit pas les chefs-lieux ; le chargement du référentiel ne réécrit jamais `seat_unit_id` (colonnes mises à jour limitées à celles de la COD-AB).
3. Un millésime est chargé dans `observation_staging`, puis basculé en **un seul fichier par base** : copie des valeurs remplacées et supprimées dans `observation_revision`, remplacement dans `observation` (une valeur inchangée garde le millésime où elle est apparue), vidage de la zone de préparation, mise à jour de `aggregate_state` et `load_state`. Comme le catalogue et les observations sont dans des bases différentes, l'ordre est : (a) `catalogue.sql` enregistre le nouveau millésime **non courant** ; (b) fichiers des bases d'observations ; (c) exports R2 ; (d) `finalisation.sql` rend le millésime courant. Un échec avant (d) laisse le millésime précédent courant ; l'exécution suivante reprend le millésime enregistré (même empreinte de contenu, type « reprise ») au lieu d'en créer un autre. Une version publiée n'est jamais réécrite : la suivante part de la plus grande version existante.
4. Chaque fichier reste sous 100 Ko par instruction ; un millésime trop gros pour un seul lot est basculé par séries, sous un drapeau « en cours » qui fait servir l'ancienne version depuis le cache.
5. L'atomicité d'un fichier en **remote** n'est pas documentée : elle sera vérifiée en staging avant toute donnée réelle.

## Conséquences
Un lecteur hors cache ne voit jamais un millésime à moitié chargé, sauf dans le cas 4 (signalé).

## Sources
Doc D1 foreign-keys, sql-statements, import-export ; rapport 02 R4 ; revue du plan I1 ; test local consigné dans ce dépôt.
