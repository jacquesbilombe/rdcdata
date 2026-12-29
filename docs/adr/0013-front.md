# ADR 0013 — Front : Astro sur Workers, léger et accessible

- Statut : accepté (proposition v1, 2026-12-28)
- Décideurs : porteur du projet ; rédigé avec l'appui d'agents de recherche

## Contexte
Connectivité chère et partielle en RDC (19,7 % à 30,6 % d'internautes selon les sources) ; Cloudflare recommande Workers + Static Assets plutôt que Pages pour un nouveau site.

## Décision
Astro sur Workers (îlots, prérendu, i18n), Observable Plot pour les graphiques, carte SVG des provinces rendue côté serveur par défaut, MapLibre + PMTiles (R2) seulement à la demande. Budget : ≤ 100 Ko compressés par page sans carte, Core Web Vitals au 75e centile mobile, WCAG 2.2 AA, tableau de données toujours disponible. Types de pages : indicateur, territoire, comparateur, carte, agrégat (tableau), thème, sources, méthodes, calendrier, API, histoire (séparée), connaissance.

## Conséquences
Le front n'est pas développé dans la fondation : seul l'emplacement `apps/web/` et ses exigences sont posés. Le code OWID n'est plus réutilisable (licence).

## Sources
Rapport 06 §(c), §(d) ; rapport 02 §R8. Voir `docs/01-etat-des-lieux/`.
