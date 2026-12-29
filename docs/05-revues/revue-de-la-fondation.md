# Revue de la fondation (code et documentation)

> 2026-12-28. Deux agents de revue indépendants, sans accès réseau ni à Cloudflare : l'un a relu le code et
> exécuté toutes les commandes (catalogue, tests Python et Worker, typage, `etl:dry` depuis le cache), l'autre a
> confronté la documentation au code. Ce document garde leurs constats et ce qui en a été fait.

## Code

| Constat | Gravité | Suite |
|---|---|---|
| Le nouveau millésime devenait courant dans le catalogue avant le chargement des observations : un échec entre les deux laissait le catalogue pointer vers des données jamais chargées, puis l'agrégat était sauté pour toujours | bloquant | Millésime enregistré non courant, rendu courant par `finalisation.sql` après observations et R2 ; type « reprise » quand la base cible est en retard ; test de non-régression ; scénario rejoué en local |
| Une version existante pouvait être réécrite (calcul depuis le millésime courant + `ON CONFLICT DO UPDATE`) | bloquant | Version suivante = plus grande version existante + 0.1.0 ; `INSERT` simple |
| Les valeurs inchangées recevaient le nouveau millésime : impossible de reconstituer un millésime passé | important | Une valeur inchangée garde le millésime où elle est apparue (`first_release` dans l'API) ; test sur trois millésimes |
| Révision non détectée si seuls le commentaire, la cellule source ou les bornes de période changent | important | Colonnes ajoutées à la comparaison (hors empreinte du fichier source, voir `publish.REV_DIFF`) |
| `--dry-run` annonçait toujours « initiale », réécrivait les exports locaux et les registres versionnés | important | Lecture des bases locales si elles existent, sortie dans `data/out/dry-run/`, registres intacts |
| Registres sans contrôle d'unicité (fusion git) ; séries nouvelles ajoutées sans drapeau | important | Doublons refusés ; `--registre` exigé hors premier chargement |
| CSV de l'API tronqué sans le signaler, sans licence | important | En-têtes `Link` (`next`, `describedby`, `license`) ; `licences` et `full_export` en JSON |
| Chaque chargement remettait à NULL chef-lieu, géométrie et dates ; un nouveau P-code COD-AB créait deux lignes courantes | important | Colonnes mises à jour limitées ; ancienne ligne de P-code fermée ; `resolve` ne renvoie que l'attribution en vigueur (`all=true` pour l'historique) |
| Erreurs 500 au lieu de 400/404 (`/v1/vocabularies/constructor`, entiers mal formés, chemin mal encodé) | mineur | Corrigé et testé |
| Pagination instable, filtre vide, `LIKE` non échappé, semaines ISO hors de leur année | mineur | Départage par identifiant, filtre vide ignoré, recherche littérale, année du milieu de période |
| Taille des instructions mesurée en caractères | mineur | Mesure en octets UTF-8, refus au-delà de 100 Ko |
| Exécution sans trace si le premier fichier échoue ; identifiant d'exécution à la seconde | mineur | `etl_run` écrit avant tout chargement ; suffixe aléatoire ; erreur d'origine jamais masquée |
| `nan`/`inf` acceptés comme valeurs ; groupes sans total ignorés en silence ; erreurs de date en anglais | mineur | Valeurs manquantes ; groupes non contrôlés signalés ; messages « Période invalide » |
| Garde wrangler contournable par `--remote=true` | mineur | Tout argument commençant par `--remote` est refusé |

Non retenu : collision possible entre un suffixe d'homonyme et un nom déjà numéroté (« Funa » homonyme et
« Funa 2 ») : l'identifiant reste unique et stable grâce au registre ; seul l'aspect est en cause.

## Documentation

Corrigé : contrôle d'orphelins inter-bases et chef-lieu marqués « à faire » ; paramètre `?release=` unifié et
marqué prévu (ADR 0007, question 25) ; garanties de l'ADR 0019 implémentées (licences, 403 sur redistribution
interdite, `min_geo_level` appliqué côté serveur) ; contrainte « pas d'assertion publiée sans citation » ajoutée au
schéma (ADR 0018) ; libellés anglais de la taxonomie chargés (`?lang=en`) ; mappage YAML → SQL situé dans
`catalog.py` (ADR 0008) ; colonnes des exports alignées sur l'API ; exemples d'identifiants `cd.adm2.*` (ADR 0005)
et test de cohérence des préfixes ; périmètre réel de la CI (ADR 0014) ; outils de qualité prévus (ADR 0011) ;
nombres et renvois (ADR 0003, 0016, 0021, 0001), clé R2 et résolution H3 (vision), exemple de CONTRIBUTING,
`CITATION.cff` (sans URL tant que le site n'est pas en ligne), calendrier OpenAPI (phase 1), question 26 (licence
de la COD-AB).

Tables de service décrites dans `modele-de-donnees.md` §6. Reste ouvert : le passage en tables `ref_*` des listes
courtes encore en `CHECK`, justifiées dans `modele-de-donnees.md` §2.
