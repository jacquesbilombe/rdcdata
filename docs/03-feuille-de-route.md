# Feuille de route

> Proposition v1 (2026-12-28). Jalons issus des rapports 08 (écosystème), 02 (plateforme), 03 (sources), 10 (extraction).

## Phase 0 — Fondation (décembre 2026 – janvier 2027) ← en cours

- [x] État des lieux en 12 rapports (`docs/01-etat-des-lieux/`)
- [x] Architecture, modèle de données, 22 ADR, revue indépendante du plan et corrections
- [x] Dépôt restructuré : `catalog/`, `db/`, `etl/`, `apps/api/`, `apps/web/`
- [x] Catalogue YAML validé par JSON Schema ; vocabulaires et taxonomie v0.2.0 chargés
- [x] Référentiel territorial : adm-2015, sante-codab-2026, codes v01 ↔ 2026
- [x] Prototype migré au nouveau modèle (COD-PS = agrégat 1001, WDI)
- [x] API `/v1` minimale ; tests Python et Worker ; CI sans secrets
- [x] `CLAUDE.md`, `CONTRIBUTING.md`, `CITATION.cff`, gabarits d'issues
- [x] Validation par agents indépendants (code, documentation) et corrections (`docs/05-revues/`)

## Phase 1 — MVP (T1 2027)

- ~30 indicateurs provinciaux (population, santé, économie) — liste dans le rapport 03 §3 : DHS 2023-24 (API),
  COD-PS, WorldPop/GRID3 v5.0 (2026), ECVM 2024 (PDF), WDI, Hansen, VIIRS, CHIRPS v3.
- Histoire : axe des périodes, SlaveVoyages (registres seulement), frise des conflits et épidémies (rapport 11).
- Connaissance : langues (Glottolog), patrimoine UNESCO, gouvernements et chefs d'État.
- Description OpenAPI de l'API v1.
- Front Astro : pages indicateur, province, thème, sources ; FR + EN, interface LN + SW-CD.
- Pilote d'extraction PDF : Annuaire statistique 2020 (revue humaine).
- Staging : vérifier l'atomicité des fichiers SQL en remote, `WITHOUT ROWID`, index partiels ; sauvegardes et sécurité (ADR 0020, 0021).
- Démarches : convention avec l'INS, avis juridique congolais, offre Workers Paid, domaine sur Cloudflare.
- Mise en ligne : **uniquement après approbation explicite du porteur**.

## Phase 2 — 2027

ouverture publique de l'API documentée (OpenAPI), graphiques intégrables, calendrier de diffusion public, journal des corrections,
DOI par millésime (Zenodo), kit journalistes, comparateur de sources (population), séries harmonisées
11 → 26 provinces, ACLED seulement si accord écrit, candidature au registre Digital Public Goods.

## Phase 3 — 2028

Paquets Python et R, export SDMX-CSV, conseil scientifique, comité éthique, kikongo ya leta et tshiluba,
recherche sémantique multilingue, niveau zone de santé.

## Phase 4 — 2029-2030

Intégration du RGPH-2, niveau territoire, banque de tableaux de type SIDRA complète, découpages historiques
1960-1966 reconstruits, partenariats universitaires et ODD (odd-dashboard.cd).
