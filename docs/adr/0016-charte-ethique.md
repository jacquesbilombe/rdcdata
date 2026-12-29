# ADR 0016 — Charte éthique

- Statut : accepté (proposition v2, 2026-12-28, corrigée après la revue indépendante `docs/05-revues/revue-du-plan.md`) ; amendé par l'ADR 0023 (point 4, élections)
- Décideurs : porteur du projet ; rédigé avec l'appui d'agents de recherche et de revue

## Contexte
Sujets sensibles : ethnicité (le recensement de 1984 demandait la « tribu »), conflits de l'Est, élections contestées, religion, violences basées sur le genre, restes humains et objets sacrés dans les musées. Incident de sécurité du Kivu Security Tracker en 2023.

## Décision
1. Aucun décompte ethnique ni croisement ethnie × politique ; les peuples sont présentés comme patrimoine, langues et géographie ; aucune étiquette ethnique sur les groupes armés.
2. Aucune donnée nominative sur des personnes privées.
3. Granularité géographique bornée : province au plus fin pour les événements violents de moins de 20 ans (`entity.min_geo_level`).
4. **Élections** : résultats nationaux et provinciaux seulement au MVP (rapport 11 rec. 7) ; toujours accompagnés des contestations documentées. Un niveau plus fin demande une décision du porteur (questions ouvertes).
5. Cartes historiques présentées comme documents datés et sourcés, jamais comme frontières revendicables.
6. Endonymes en premier ; exonymes péjoratifs marqués et jamais en titre.
7. Principes CARE pour les peuples autochtones (loi n° 22/030).
8. Aucune image de restes humains ni d'objet sacré hébergée ou affichée (`media.cultural_restriction`).
9. Sensibilité sur chaque thème (drapeau `theme.sensitive`) et niveau gradué sur chaque entité (`entity.sensitivity` : faible, modérée, élevée, sévère) ; revue éthique humaine avant publication des contenus « élevée » ou « sévère ».
10. **Sécurité des relecteurs** : les noms des relecteurs ne sont jamais publiés sans leur accord ; seuls les rôles apparaissent (ADR 0021).
11. Formulaire public de signalement et journal des corrections.

## Conséquences
Un comité de relecture éthique est à constituer (question ouverte).

## Sources
Rapport 05 §4 ; rapport 08 §R17 ; rapport 07 §R8 ; rapport 11 rec. 7 ; rapport 12 ; revue du plan M14, I11.
