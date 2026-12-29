# ADR 0026 — Données de l'INSP : séries téléchargeables avec crédit et lien

- Statut : accepté (2026-12-29)
- Décideurs : porteur du projet
- Amende : ADR 0024, point 2 (téléchargement en masse), pour l'INSP seulement

## Contexte
L'INSP publie chaque jour des rapports de situation épidémique (PDF natifs, cas et décès par province et par zone
de santé), sous la mention « Tous droits réservés », sans conditions d'utilisation et avec un `robots.txt` qui
autorise la collecte générique (rapport 13). L'ADR 0024 classe ces chiffres en `unknown` / `link_only` : affichés
et cités, mais sans téléchargement en masse.

Une demande écrite de confirmation à l'INSP n'aurait, selon le porteur, pas de réponse. Le porteur veut que les
séries d'épidémies soient téléchargeables, avec le crédit et le lien de la source toujours présents.

## Décision
1. L'INSP a sa propre fiche de licence, `LicenseRef-INSP-RDC-non-specifiee` : classe `unknown` (aucune licence
   déclarée par l'INSP), redistribution `aggregate_only`. Les séries que rdcdata construit à partir des rapports
   de l'INSP sont téléchargeables (CSV, API `/data`).
2. **Crédit et lien toujours présents** : sur chaque graphique et chaque page, dans chaque fichier téléchargé et
   dans chaque réponse de l'API, la mention « Source : Institut national de santé publique (INSP), RDC » et le
   lien vers le rapport d'origine (numéro, date, URL).
3. Ce qui ne change pas :
   - les PDF de l'INSP ne sont jamais redistribués ;
   - la source n'est jamais présentée comme sous licence ouverte ni comme statistique officielle de rdcdata ;
   - aucun usage des rapports pour entraîner un modèle (`ai-train=no`) ;
   - collecte limitée à une requête par jour et aux nouveaux PDF, avec cache local ;
   - petits effectifs masqués par zone de santé (ADR 0023, point 6) ; retrait sur demande (ADR 0024, point 5).
4. Les autres sources sans licence restent en `link_only` (ADR 0024). Toute autre exception passe par un ADR.

## Conséquences
- Organisation `insp` et source `insp.sitrep-ebola` (statut `prevu`) dans le catalogue.
- Le risque est faible : chiffres de santé publique diffusés pour informer, crédités et liés, sans usage
  commercial ; il reste à trancher par l'avis juridique (E9) avec les autres questions du rapport 13 §6.

## Sources
Rapport `docs/01-etat-des-lieux/13-sources-publiques-congolaises.md` ; https://insp.cd/robots.txt et
https://insp.cd/sitrep/ (lus le 2026-12-29) ; ADR 0010, 0023, 0024.
