# ADR 0025 — Retour de l'incidence de la pauvreté (ECVM 2024) au MVP

- Statut : accepté (2026-12-29)
- Décideurs : porteur du projet
- Amende : ADR 0023, point 4 et annexe (liste des indicateurs du MVP)

## Contexte
L'ADR 0023 (point 4) avait sorti du MVP l'indicateur E1 (incidence de la pauvreté par province, ECVM 2024), qu'on
croyait disponible seulement en PDF, et l'avait remplacé par la réserve R2 (prix d'un panier alimentaire, PAM).
Le rapport 13 a trouvé les 26 valeurs provinciales sur le portail de l'INS (`ins.gouv.cd/statistiques/pauvrete`),
avec export CSV et Excel ; l'ADR 0024 permet de les reprendre comme faits cités.

## Décision
1. E1 revient au MVP **et R2 reste** : le MVP compte 31 indicateurs provinciaux (domaine Économie : 8).
2. Source d'E1 : portail de l'INS, export CSV, licence `LicenseRef-INS-RDC-non-specifiee` (`link_only`), citée
   « INS, ECVM 2024 » avec lien et date de consultation (ADR 0024).
3. Avant publication, l'étape E2 vérifie :
   - la période de référence et la définition (seuil de pauvreté) contre le rapport ECVM 2024 ;
   - que les 26 valeurs correspondent aux tableaux du rapport ;
   - le chiffre national : celui du rapport ECVM, pas la moyenne non pondérée affichée par le portail.
4. Un écart non résolu entre le portail et le rapport renvoie E1 à l'étape E8.

## Conséquences
- Le téléchargement CSV est fait une seule fois, à la main, et mis en cache (`data/cache/`) ; aucune collecte
  automatisée du portail.
- La feuille de route (E1, E2) passe à 31 indicateurs.

## Sources
Rapport `docs/01-etat-des-lieux/13-sources-publiques-congolaises.md` §3 ; ADR 0023 ; ADR 0024 ;
https://ins.gouv.cd/statistiques/pauvrete (consulté le 2026-12-29).
