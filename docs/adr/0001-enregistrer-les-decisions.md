# ADR 0001 — Enregistrer les décisions d'architecture

- Statut : accepté (proposition v1, 2026-12-28)
- Décideurs : porteur du projet ; rédigé avec l'appui d'agents de recherche

## Contexte
Le projet vise une très grande ampleur (référence nationale) et sera repris par d'autres personnes et par des agents. Sans trace écrite, les décisions seraient refaites ou oubliées.

## Décision
Chaque décision structurante est un ADR court (Contexte, Décision, Conséquences, Sources) dans `docs/adr/NNNN-titre.md`, numéroté. Tant qu'un ADR est au statut « proposé », il peut être amendé (la version est notée dans son statut) ; une fois « accepté », il est immuable et une décision remplacée reçoit le statut « remplacé par NNNN ». Les preuves vivent dans `docs/01-etat-des-lieux/`.

## Conséquences
Toute PR qui change l'architecture ajoute ou met à jour un ADR. `CLAUDE.md` pointe vers ce dossier pour les sessions d'agents.

## Sources
Format inspiré de MADR (https://adr.github.io/madr/). Voir `docs/01-etat-des-lieux/`.
