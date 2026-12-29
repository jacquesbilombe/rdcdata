# ADR 0012 — Extraction documentaire avec double extraction et revue humaine

- Statut : accepté (proposition v1, 2026-12-28)
- Décideurs : porteur du projet ; rédigé avec l'appui d'agents de recherche

## Contexte
Le différenciateur est de transformer les PDF en tableaux fiables ; aucun outil n'est fiable sur les vieux scans et les modèles vision-langage produisent des chiffres plausibles mais faux.

## Décision
Ne passer par un PDF que s'il n'existe aucune source lisible par machine (demander d'abord les fichiers Excel). Deux extractions indépendantes (Docling + Camelot/pdfplumber pour les PDF natifs ; OCR + modèle vision-langage pour les scans), comparaison cellule par cellule, contrôles arithmétiques, revue humaine obligatoire avec découpe d'image, journal des corrections en ajout seul. Base `extraction`. Une observation issue d'un PDF pointe vers sa cellule.

## Conséquences
Le coût est humain (≈ 7 à 18 jours-personne par annuaire). Pilote sur l'Annuaire statistique 2020 avant d'industrialiser.

## Sources
Rapport 10 ; rapport 06 §R12. Voir `docs/01-etat-des-lieux/`.
