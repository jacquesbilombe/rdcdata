# ADR 0010 — Politique de licences et d'attribution

- Statut : accepté (proposition v1, 2026-12-28) ; amendé par l'ADR 0023 (contenus produits par rdcdata, projet non commercial)
- Décideurs : porteur du projet ; rédigé avec l'appui d'agents de recherche

## Contexte
Les licences des sources vont du domaine public à l'interdiction de redistribuer (ACLED, microdonnées DHS, BCC), en passant par le partage à l'identique (ODbL) et le non commercial (D-PLACE, OMS, SlaveVoyages imputé).

## Décision
Trois couches : code Apache-2.0 ; contenus produits par rdcdata CC BY 4.0 ; données sous la licence de leur source (identifiant SPDX ou `LicenseRef-`). Chaque licence a une classe (`open`, `share_alike`, `non_commercial`, `contractual`, `unknown`) et un régime de redistribution qui pilotent automatiquement ingestion, affichage, téléchargement et API. Attribution TASL sous chaque graphique, sur la page, dans chaque paquet et sur `/sources`. rdcdata n'ajoute jamais de restriction.

## Conséquences
ACLED exclu sans accord écrit (UCDP à la place) ; ODbL jamais fusionné dans un paquet CC BY ; NC dans des paquets séparés ; sources sans licence affichées avec « droits réservés à la source » et sans téléchargement en masse.

## Sources
Rapport 06 §(a) ; rapport 03 ; EULA ACLED 2025. Voir `docs/01-etat-des-lieux/`.
