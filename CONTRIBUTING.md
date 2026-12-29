# Contribuer à rdcdata.org

Merci ! Le projet vise à devenir la référence de données ouvertes sur la RD Congo. Toute contribution doit
préserver trois choses : la **traçabilité** de chaque chiffre, le **respect des licences** et la **neutralité**.

## Langue
Issues, PR, commentaires de code, messages de commit et documentation : **en français**.

## Ajouter une source ou un agrégat
1. Vérifier la licence sur la page officielle du producteur (pas sur un agrégateur) et la citer.
2. Ajouter la licence, l'organisation et la source dans `catalog/` si elles n'existent pas.
3. Déclarer l'agrégat dans `catalog/agregats/` (identifiant dans la plage du domaine, voir `catalog/README.md`).
4. Écrire ou réutiliser un adaptateur ETL ; les téléchargements passent par le cache.
5. `npm run etl:dry` puis les tests ; joindre à la PR le résumé de couverture et les contrôles.

## Règles
- Un identifiant publié (agrégat, variable, catégorie, thème, unité) n'est **jamais** réutilisé ni renommé.
- Les totaux publiés par une source sont gardés tels quels ; les écarts sont documentés dans une note.
- Aucune donnée personnelle, aucun décompte ethnique (charte éthique, ADR 0016).
- Toute décision d'architecture passe par un ADR (`docs/adr/`).
- Aucun déploiement depuis une PR.

## Messages de commit
Phrase courte à l'indicatif ou à l'infinitif, en français : « Ajoute l'agrégat de la couverture vaccinale par province ».
