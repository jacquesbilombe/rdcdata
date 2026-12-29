# ADR 0015 — Langues et internationalisation

- Statut : accepté (proposition v1, 2026-12-28) ; amendé par l'ADR 0023 (langues au lancement et relecture)
- Décideurs : porteur du projet ; rédigé avec l'appui d'agents de recherche

## Contexte
La RDC a quatre langues nationales (lingala, swahili, kikongo ya leta, tshiluba) et le français. CLDR ne couvre bien que `fr-CD` et `sw-CD` ; `Intl` retombe en silence sur la langue du système pour `lua`, `ktu`.

## Décision
Étiquettes BCP 47 : `fr` (source et repli final), `en`, `ln`, `sw-CD`, `ktu` (kikongo ya leta, et non `kg`), `lua` (tshiluba, et non `lu`). Textes canoniques en français dans les tables ; autres langues dans `translation` avec statut (machine → à relire → relu → validé) et empreinte du texte source. Chaîne de repli explicite vers `fr-CD`. Traduction automatique seulement comme brouillon (FR→LN chrF++ 45) ; kikongo et tshiluba par des humains ; glossaire statistique multilingue.

## Conséquences
MVP : interface en fr/en/ln/sw-CD ; ktu et lua dès que des traducteurs sont trouvés. Aucun libellé inventé.

## Sources
Rapport 05 §5 ; rapport 10 §4 ; registre IANA ; CLDR 49. Voir `docs/01-etat-des-lieux/`.
