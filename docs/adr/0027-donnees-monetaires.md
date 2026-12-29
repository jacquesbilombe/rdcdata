# ADR 0027 — Données monétaires et de change : FMI automatisé, BCC à la main

- Statut : accepté (2026-12-29) ; vérification des codes du FMI faite le même jour (rapport 13 §3.2) : M2 vient
  de la BCC, le « Broad Money » du FMI n'étant pas le M2 ; base monétaire au FMI jusqu'à 2026-M03 (`NDMBM_MAI`)
- Décideurs : porteur du projet (question : comment obtenir les données de la BCC sans script ?) ; rédigé avec
  l'appui d'agents de recherche

## Contexte
La BCC publie des tableaux de bord avec export CSV et XLSX (cours de change quotidiens de 21 devises depuis 2017,
taux d'intérêt, situation monétaire, réserves, Bons BCC, IPC). Ses mentions légales permettent la reproduction
« à des fins d'information, d'étude ou de recherche » avec la source et la date, et interdisent l'usage commercial,
la collecte automatisée, l'archivage systématique et la rediffusion automatisée par scripts (rapport 13).

Le FMI republie une partie de ces séries, transmises par la BCC, par une API SDMX 3.0 sans clé ; ses conditions
pour les données statistiques permettent la rediffusion avec attribution, l'usage commercial étant soumis à
demande. Vérifié le 2026-12-29 pour la RDC :

| Série | FMI (automatisable) | Dernière période | Ailleurs |
|---|---|---|---|
| Change CDF/USD, moyenne et fin de période | ER, mensuel | 2026-M01 | WDI annuel (2025) |
| Change quotidien, 21 devises | — | — | **BCC seulement** |
| Taux directeur | MFS_IR, mensuel | 2026-M06 | BCC (date exacte des décisions) |
| IPC, inflation mensuelle | CPI arrêté en 2017-M02 | — | **INS** (`ins.gouv.cd`) ou BCC ; WEO annuel (2025) |
| M2 | « Broad Money » (`BM_MAI`), mensuel, **différent du M2 de la BCC** (rapport 13 §3.2) | 2026-M03 | **BCC** ; WDI annuel |
| Base monétaire | MFS_MA `NDMBM_MAI`, identique à la BCC | 2026-M03 | BCC pour la suite |
| Réserves internationales | IL, mensuel | 2024-M08 | BCC pour la suite ; WDI 2023 |
| Balance des paiements | BOP, trimestriel | 2026-T1 | WDI annuel |

## Décision
1. **Collecte automatisée : FMI et Banque mondiale seulement.** Une requête par série et par mois, cache dans
   `data/cache/`, sans boucle. Attribution « Source : International Monetary Fund, {jeu}, {lien} » sur chaque
   série ; séries téléchargeables (licence `LicenseRef-FMI-donnees-statistiques`, non commerciale, comme
   rdcdata, ADR 0023 point 1).
2. **BCC : export manuel par le porteur**, une fois par mois, des seules séries utilisées (change quotidien,
   réserves et base monétaire récentes, taux directeur aux dates de décision), déposé dans `data/cache/bcc/`.
   L'ETL lit ces fichiers et n'interroge jamais `bcc.cd`. Aucune collecte, aucun archivage systématique.
3. **Affichage des séries de la BCC** : chiffres affichés et cités (« Banque Centrale du Congo », date de
   publication, lien), sans téléchargement en masse ni accès aux séries par l'API (`link_only`), pour ne pas faire
   de rdcdata un relais automatisé de la BCC.
4. **IPC** : portail de l'INS (export manuel, ADR 0024) ; BCC en contrôle.
5. **Écarts** : quand le FMI et la BCC diffèrent sur la même période, les deux sont affichés et la BCC est
   indiquée comme référence (« seules les publications officielles de la BCC font foi »).
6. **Demande facultative** : le porteur peut demander à la BCC (info@bcc.cd) une autorisation écrite d'accès
   automatisé ; une réponse positive ferait l'objet d'un nouvel ADR.

## Conséquences
- Catalogue : organisations `bcc` et `fmi` ; sources `bcc.statistiques`, `fmi.er`, `fmi.mfs`, `fmi.bop`,
  `ins.portail-statistique` (statut `prevu`) ; licences `LicenseRef-BCC-mentions-legales` et
  `LicenseRef-FMI-donnees-statistiques`.
- Codes du FMI vérifiés contre la BCC le 2026-12-29 (rapport 13 §3.2).
- Coût humain : quelques minutes par mois d'export manuel pour le porteur.

## Mise en œuvre (2026-12-29)
- Adaptateur `fmi.sdmx` (`etl/rdcdata_etl/sources/fmi.py`) et agrégat 13001 (statut `brouillon`) : trois
  requêtes (ER, MFS_IR, MFS_MA), mises en cache ; taux de change repris à partir de juillet 1998.
- Guide de l'export manuel : `docs/06-guides/export-mensuel-bcc.md`.
- Premier export de la BCC le 2026-12-29 ; adaptateur `bcc.export_manuel` et agrégat 13002 (statut `brouillon`) ;
  comparaison avec le FMI sur tout l'historique commun : rapport 13 §3.2.

## Sources
Rapport `docs/01-etat-des-lieux/13-sources-publiques-congolaises.md` ; https://www.bcc.cd/mentions-legales ;
https://www.bcc.cd/statistiques/secteur-exterieur/cours-de-change ; https://www.imf.org/en/About/copyright-and-terms
(« Special Terms for Statistical Data ») ; https://data.imf.org/en/Resource-Pages/IMF-API ; API WDI
`api.worldbank.org/v2`.
