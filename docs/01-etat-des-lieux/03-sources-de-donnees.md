# 03 — Inventaire des sources de données sur la RDC

> Mission 03 de l'état des lieux de rdcdata.org. Vérification faite le 2026-12-28.
> **Mise à jour 2026-12-29 (rapport 13)** : l'INS publie ses indicateurs sur `ins.gouv.cd` (export CSV et Excel,
> dont la pauvreté ECVM par province) ; les données de l'ITIE-RDC sont sous ODC-By et incluent le cadastre minier ;
> l'annuaire sanitaire 2023 de l'extranet OMS est peut-être celui du Burundi. Les sources nationales sont revues
> dans `13-sources-publiques-congolaises.md`.
> Méthode : lecture des pages officielles (WebFetch, curl, recherche web) par quatre agents spécialisés : sources nationales, API internationales, géo/climat/conflits, histoire. Le rédacteur a ensuite consolidé les résultats.
> Requêtes de métadonnées isolées (aucune boucle) :
> - API DHS : liste des enquêtes CD, puis contrôle des identifiants d'indicateurs ;
> - catalogue de la Microdata Library de la Banque mondiale (COD) ;
> - CKAN HDX (COD-AB et COD-PS de la RDC) ;
> - `ghoapi.azureedge.net/api/DIMENSION` ;
> - geoBoundaries COD ADM1.
>
> Légende de vérification :
> - **[C]** confirmé : la page officielle a été lue ;
> - **[R]** vu seulement dans un extrait de recherche ou une source secondaire ;
> - **[D]** déduit ou non vérifié.
>
> Priorité pour rdcdata : **MVP** (T1 2027), **P2** (phase 2), **Plus tard**.
> Difficulté : **F** faible (API ou CSV propre), **M** moyenne (fichiers à harmoniser, clé, inscription), **É** élevée (PDF, scraping interdit, accès sur place, licence à négocier).

---

## 1. Résumé

1. **Niveau provincial (26 provinces).** Trois sources solides et réutilisables couvrent le MVP :
   - l'**EDS-RDC 2023-2024** (API DHS : indicateurs agrégés, avec citation) ;
   - la **COD-AB / COD-PS d'OCHA** (CC BY-IGO) ;
   - **WorldPop / GRID3** (CC BY 4.0).

   L'**ECVM 2024** de l'INS ajoute la pauvreté par province. Elle n'existe qu'en rapport PDF, sans licence affichée et sans microdonnées publiques.
2. **Les sources nationales congolaises sont les plus difficiles d'accès.**
   - Le site de l'INS bloque les accès automatisés (Cloudflare 403).
   - Le SNIS/DHIS2 exige un compte.
   - Les ministères publient des PDF « Tous droits réservés ».
   - La **BCC interdit explicitement le moissonnage et la rediffusion automatisés**.
3. **Les sources internationales sont presque toutes sous CC BY 4.0 ou CC BY-IGO**, mais au niveau pays seulement : WDI, FAO, ILOSTAT, OMS data.who.int, UCDP, Hansen, ERA5 (CC BY depuis le 02/07/2025), VIIRS.
4. **Sources interdites ou restreintes en redistribution brute :**
   - **ACLED** : CLUF propriétaire, pas de tableau de bord concurrent ;
   - **GADM** ;
   - **microdonnées DHS, MICS et Banque mondiale** (PUF et Licensed) ;
   - **IHME GBD** ;
   - **UN Comtrade** brut ;
   - **Ethnologue** ;
   - **Joshua Project** ;
   - **WorldClim** (aucune licence) ;
   - **BCC** (scraping).

   Les jeux **non commerciaux** suivants sont à isoler : D-PLACE (CC BY-NC 4.0), SlaveVoyages imputé (CC BY-NC 3.0 US), AfricaMuseum (CC BY-NC-SA 2.0 BE), ARSOM (CC BY-NC-ND 4.0).
5. **Partage à l'identique** : OSM, healthsites.io, geoBoundaries COD (ODbL) et UIS (CC BY-SA 4.0). Ces couches doivent être tenues séparées dans une « base collective ».
6. **Livrables clés** : tableau de synthèse priorisé (§2.16) et **35 indicateurs provinciaux du MVP** (30 retenus et 5 de réserve, §2.17). 23 identifiants d'indicateurs DHS ont été contrôlés directement dans l'API.
7. **Alertes récentes :**
   - le RGPH-2 (dénombrement annoncé pour juillet 2027) ;
   - le domaine `rgph-rdc.org` est détourné vers un site de casino ;
   - le CIA World Factbook est arrêté depuis février 2026 ;
   - CHIRPS v2 s'arrête après décembre 2026 ;
   - le Kivu Security Tracker est mort (intégré à ACLED de 2018 à 2023) ;
   - l'API UCDP exige un jeton.

---

## 2. Constats détaillés

### 2.0 Règle de lecture des licences pour rdcdata.org

| Régime | Exemples | Ce que rdcdata peut faire |
|---|---|---|
| Domaine public / CC0 | CHIRPS, TerraClimate, GRIP4, OurAirports, Natural Earth, USGS | Tout republier ; citation recommandée |
| CC BY 4.0 / CC BY-IGO / ODC-BY | WDI, FAO, ILOSTAT (≥ 03/05/2023), WorldPop, GRID3 [R], Hansen, UCDP, ERA5, VIIRS, COD-AB/PS, IPIS, Maddison, Glottolog | Republier brut et dérivé, avec attribution exacte |
| Partage à l'identique (ODbL, CC BY-SA) | OSM, healthsites.io, geoBoundaries COD, UIS | Republier, mais toute base dérivée publiée reste sous la même licence ; couches à isoler |
| Non commercial (NC, NC-SA, NC-ND) ou commercial sur permission | D-PLACE, SlaveVoyages (imputé), RMCA, ARSOM ; FMI et API BM (commercial sur permission / CGU non commerciales) | Possible si rdcdata reste non commercial ; afficher la licence propre ; ND = pas de modification |
| Interdiction de redistribution | ACLED, GADM, microdonnées DHS/MICS/BM (PUF, Licensed), IHME, Comtrade brut, Ethnologue, Joshua Project | **Agrégats transformés non réversibles ou liens uniquement** |
| Aucune licence affichée (« Tous droits réservés ») | INS, ECVM (PDF), ministères (Plan, Santé, Mines, Budget), ITIE-RDC, CENI, WorldClim | Citer les **chiffres** (faits) avec source et lien ; ne pas rediffuser les documents ; demander une convention |

> Le dernier point (« les chiffres sont des faits ») est une interprétation juridique **[D]**. Elle doit être confirmée par un juriste avant la mise en production. Voir les questions ouvertes.

---

### 2.1 Démographie

| Source | Producteur | URL | Accès | Licence / redistribution | Granularité | Période | Fréquence | Prio. | Diff. |
|---|---|---|---|---|---|---|---|---|---|
| **COD-PS RDC** | OCHA RDC (GT IM, population par zone de santé) | data.humdata.org/dataset/cod-ps-cod | CSV/XLSX ; API CKAN | **CC BY-IGO** [C, métadonnées CKAN] | adm0/1/2, âge et sexe par ratios provinciaux | 2019, 2020, projection 2024 | ~2 ans | **MVP** (déjà dans le prototype) | F |
| **COD-AB RDC** | OCHA FISS ; source GRID3 (CIESIN) et MSPHP, modifiée par l'OMS | data.humdata.org/dataset/cod-ab-cod | SHP/GeoJSON ; CKAN | **CC BY-IGO** [C, CKAN] | adm0-2 (zones de santé, cf. avertissements) | Version du 26/11/2026, modifiée le 18/12/2026 | Annuelle | **MVP** | F |
| WorldPop Global2 R2025A | WorldPop (Southampton) | hub.worldpop.org/geodata/listing?id=135 | GeoTIFF ; REST `worldpop.org/rest/data/...?iso3=COD` | **CC BY 4.0** [C] | 100 m / 1 km, contraint, âge et sexe | 2015-2030 | Version alpha | **MVP** (contrôle croisé) | M |
| WorldPop ascendant RDC (WOPR) | WorldPop + GRID3 | wopr.worldpop.org/?COD/Population | GeoTIFF/CSV | Non affichée sur la page (CC BY 4.0 [D]) | ~100 m ; **province et zone de santé** (v5.0) | v5.0 du 23/12/2026 [C] | Irrégulière | **MVP** (à confirmer) | M |
| ONU WPP 2024 | UN DESA | population.un.org/dataportal/about/dataapi | API REST (jeton Bearer gratuit [S]) | CC BY 3.0 IGO [S] | Pays | 1950-2100 | Biennale | MVP (cadre national) | F |
| RGPH 1984 (« Recensement scientifique ») | INS (projets PNUD ZAI/83/019) | ireda.ceped.org/inventaire/ressources/cod-1984-rec-t1_totaux_definitifs.pdf | PDF (CEPED) | Aucune licence indiquée | Région, sous-région, zone, collectivité [R] | 1984 | Unique | P2 (référence historique) | É |
| RGPH-2 | INS / Ministère du Plan / BCR | plan.gouv.cd/projet_programmes/recensement-general-de-la-population-et-de-lhabitat/ | — | — | — | Cartographie lancée le 28/09/2026 ; dénombrement **annoncé pour juillet 2027** [C, titre actualite.cd] | — | Plus tard (veille) | — |
| ONIP (identification) | ONIP | — | Aucune donnée publique | — | — | Lancement annoncé fin 2026 [R] | — | Veille | — |
| Projections INS | INS | ins-rdc.org (**403 Cloudflare**) | Inconnu | Non vérifiable | Province [D] | — | — | P2 | É |
| Subnational Population DB | Banque mondiale | datacatalog.worldbank.org/search/dataset/0040218 | API/DataBank | CC BY 4.0 [C] | admin1 (présence de la RDC **non confirmée**) | 2000-2016, figée | — | Plus tard | F |

Points clés :
- **Écart de cadrage démographique.** L'ECVM 2024 utilise un total de **94,47 M** d'habitants [C, PDF de l'ECVM]. L'UNFPA donne **112,8 M** pour 2025 [R, https://www.unfpa.org/fr/data/world-population/CD]. Le portail devra afficher plusieurs estimations, chacune avec sa source, et ne jamais publier un chiffre « officiel » unique.
- **Lien BCR à exclure.** `https://www.rgph-rdc.org/`, lien « BCR » du site du Ministère du Plan, mène aujourd'hui à un **site de casino** [C]. À ne jamais référencer.
- **Avertissements CKAN sur la COD-AB 2026** [C] :
  - 6 p-codes de zones de santé de la v01 ont changé ;
  - le contour national diffère d'environ 22 570 km² (lacs et fleuves hors unités) ;
  - les couches `_em` conservent l'ancien contour.

  Cela confirme le constat du prototype : le format des P-codes a changé.

### 2.2 Santé

| Source | Producteur | URL | Accès | Licence / redistribution | Granularité | Période | Fréquence | Prio. | Diff. |
|---|---|---|---|---|---|---|---|---|---|
| **EDS-RDC 2023-2024 (DHS-8)** | INS + ESP Kinshasa, ICF (DHS Program) | dhsprogram.com/methodology/survey/survey-display-597.cfm ; rapport FR393 (août 2025) | **API REST** api.dhsprogram.com (JSON/CSV/GeoJSON, `breakdown=subnational`, `returnGeometry`) | **API : citation obligatoire, pas de clause anti-redistribution des agrégats** [C, api.dhsprogram.com/html/terms.cfm]. **Microdonnées : redistribution interdite**, y compris « within any tool/dashboard » [C, dhsprogram.com/data/Terms-of-Use.cfm] | **26 provinces** (domaines d'étude) [C, microdata.worldbank.org/catalog/7852] ; GPS des grappes (microdonnées seulement) | Oct. 2023 - janv. 2024 ; 26 520 ménages | ~10 ans | **MVP** | F |
| EDS 2013-14 / 2007 | Idem | api.dhsprogram.com (CD2013DHS, CD2007DHS) [C] | API | Idem | 2013-14 : 11 anciennes provinces + 26 « pour la plupart des indicateurs » [C] ; 2007 : 11 [D] | 2007, 2013-14 | — | **MVP** (séries) | M (correspondance 11 → 26) |
| DHS Spatial Data Repository | ICF | spatialdata.dhsprogram.com/data | SHP/GeoJSON des limites d'enquête | **ODbL 1.0 / DbCL 1.0** [C] | Limites des régions d'enquête | — | — | MVP (jointure) | F |
| STATcompiler | ICF | statcompiler.com | Web | Idem API | Province | — | — | Référence | — |
| MICS 2010 (MICS4) | INS + UNICEF | microdata.worldbank.org/catalog/1313 [C] | Microdonnées sur inscription (mics.unicef.org **403**) | Recherche seulement, citation [R] ; **redistribution des microdonnées interdite** [D] | 11 anciennes provinces [C] | 2010 | — | P2 (rapports) | M |
| MICS-Palu 2017-2018 (MICS6) | INS + UNICEF | microdata.worldbank.org/catalog/4151 [C] | Accès « remote » (site MICS) | Citation, pas de licence ouverte [C] | Rapports provinciaux (ex. Haut-Katanga, Kwango) [R] → 26 provinces [D] | 2017-18 | — | P2 | M |
| SNIS / DHIS2 | Ministère de la Santé (SNIS) | snisrdc.com | **Connexion requise** ; aucun tableau de bord public trouvé [C] | Non affichée | Province, zone et aire de santé, structure [D] | — | Mensuelle [D] | P2 (convention nécessaire) | É |
| Annuaire des statistiques sanitaires 2023 | MSPHP / SNIS | PDF hébergé par l'OMS (> 10 Mo, non lu) [R] | PDF | « Tous droits réservés » (sante.gouv.cd) [C] | Zone de santé [R] | 2023 | Annuelle [D] | P2 | É |
| OMS GHO OData | OMS | who.int/data/gho/info/gho-odata-api [C] | OData `ghoapi.azureedge.net/api`, sans authentification ; **répond encore au 28/12/2026** [C] | data.who.int : **CC BY 4.0** [C] ; ancienne politique who.int : usage « santé publique », non commercial [C] (deux régimes) | Pays | Variable | Continue | MVP (national) | F |
| OMS xMart public | OMS | extranet.who.int/xmart4/docs/xmart_api/use_API.html [C] | OData, sans authentification pour les marts publics | Idem | Pays | — | — | Plus tard | M |
| **Malaria Atlas Project** | MAP (Telethon Kids) | malariaatlas.org/open-access-policy/ [C] | Portail, rasters ~5 km, tableaux admin1 | **CC BY 3.0 Unported** [C] | **admin1** + raster | 2000+ | Annuelle | **MVP** | M |
| **GRID3 : établissements, zones et aires de santé** | GRID3 (CIESIN, WorldPop, UNFPA) + MSPHP/PNLP | grid3.org/geospatial-data-drc [C] | data.grid3.org (rendu en JS) ; GPKG/SHP | Aucune licence sur la page RDC ; notes de version : **CC BY 4.0** [R] | Point (établissement), polygone (ZS, AS, antennes) | **v10.0 décembre 2026** [C] | Plusieurs fois par an | **MVP** | M |
| healthsites.io | Healthsites / OSM | healthsites.io [C] | API, GeoJSON, CSV | **ODbL** [C] | Point | Courant | Continue | P2 | F |
| WUENIC (vaccination) | OMS / UNICEF | — | Via GHO et UNICEF | Non trouvée [D] | Pays | Révision 2025 publiée le 07/07/2026 [S] | Annuelle | P2 | F |
| IHME GBD | IHME | healthdata.org (**403**) | Compte | **Non commercial, pas de redistribution ni d'hébergement sans accord écrit** [S] | Pays | 1990+ | Par cycle | **Liens seulement** | — |

### 2.3 Éducation

| Source | Producteur | URL | Accès | Licence | Granularité | Période | Fréquence | Prio. | Diff. |
|---|---|---|---|---|---|---|---|---|---|
| EDS 2023-24 (alphabétisation, fréquentation scolaire) | INS / DHS | API DHS (ED_LITR_W_LIT, ED_LITR_M_LIT, ED_NARP_B_BTH : identifiants contrôlés [C]) | API | Citation [C] | 26 provinces | 2023-24 | ~10 ans | **MVP** | F |
| Annuaire statistique de l'EPST / SIGE | Ministère de l'EPST (CTSE) | Aucun portail public trouvé ; dernier annuaire attesté : 2017-2018 [R] | PDF | Non vérifiée | Province éducationnelle, sous-division [D] | ≤ 2018 | Annuelle (théorique) | P2 | É |
| UNESCO UIS | UIS | databrowser.uis.unesco.org/resources [C] ; API api.uis.unesco.org (doc en JS) | API sans clé mentionnée ; téléchargement en vrac (BDDS) | **CC BY-SA 4.0** (partage à l'identique) [C, databrowser.uis.unesco.org/terms-and-conditions] | Pays | 1970+ [D] | Semestrielle [D] | P2 | F |
| GRID3 écoles et lieux de culte | GRID3 | grid3.org/geospatial-data-drc [C] | Hub | CC BY 4.0 [R] | Point ; 5 provinces seulement (Haut-Katanga, Kasaï, Kasaï-Oriental, Kinshasa, Lomami) [C] | Mai 2024 | — | P2 | M |
| ECVM 2024 (scolarisation) | INS | PDF de l'ECVM (voir §2.4) | PDF | Aucune affichée | 26 provinces | 2024 | — | P2 | É |
| MICS 2017-18 (éducation) | INS / UNICEF | voir §2.2 | — | — | — | — | — | P2 | M |

### 2.4 Économie et finances publiques

| Source | Producteur | URL | Accès | Licence / redistribution | Granularité | Période | Fréquence | Prio. | Diff. |
|---|---|---|---|---|---|---|---|---|---|
| **ECVM 2024** | INS / Ministère du Plan (appui BM, PNUD) | PDF : undp.org/sites/g/files/zskgke326/files/2026-02/undp-cd-rapport_final_ecvm_rdc_2024_1.pdf [C] | **Rapport PDF uniquement** ; microdonnées **absentes** de la Microdata Library [C, catalogue COD] | **Aucune licence affichée** [C] | **26 provinces** + urbain/rural [C] | Collecte août-nov. 2024 ; 23 040 ménages ; rapport de déc. 2025, publié le 12/02/2026 | Ponctuelle (précédente : 2012) | **MVP** (pauvreté) | É (extraction PDF) |
| Enquête 1-2-3 2005 / 2012 | INS (AFRISTAT, DIAL) | datacatalog.ihsn.org/catalog/9258 [C] ; Université d'Anvers [C] | Microdonnées SPSS/Stata via Anvers (redistributeur académique) | Citation, aucune licence [C] | 2012 : 26 anciens districts (= provinces actuelles) + Kinshasa [C] | 2004-05, 2012 | — | P2 (séries de pauvreté) | M |
| **Banque mondiale WDI (API v2)** | Banque mondiale | datahelpdesk.worldbank.org/knowledgebase/articles/889392 [C] | API sans clé [C] ; JSON | **CC BY 4.0** + exceptions de tiers [C, worldbank.org/ext/en/legal/terms-conditions/datasets] ; CGU générales : **API à usage non commercial** [C] | Pays | 1960+ | Continue | **MVP** (14 indicateurs déjà dans le prototype) | F |
| BM Data360 | Banque mondiale | data360.worldbank.org/en/int/about [C] | API (doc en JS) ; serveur MCP officiel [C] | CC BY 4.0 + exceptions [C] | Pays (+ « location ») | — | Bêta | P2 | M |
| BM SPID / GSAP | Banque mondiale | blogs.worldbank.org/en/opendata/mapping-poverty-at-the-subnational-level--insights-from-the-worl0 [C] | Geospatial Poverty Portal (PIP) | Non indiquée [D] | admin1 (RDC non vérifiée) | 2010, 2019, 2021 | Ponctuelle | P2 | M |
| BM Microdata Library | Banque mondiale | microdata.worldbank.org/index.php/catalog?country[]=COD [C] (93 études) | Open / Public use / Licensed / External | Open : redistribuable ; **PUF et Licensed : « shall not be redistributed »** [C, /terms-of-use] | Ménage, entreprise | Selon l'étude | — | P2 (agrégats) | M |
| Enterprise Surveys RDC | BM | Microdata Library (2006-2024) [C] | Externe ou sur inscription | Idem | Entreprise | 2006-2024 | ~5 ans | Plus tard | M |
| **FMI (data.imf.org, SDMX 2.1 / 3.0)** | FMI | data.imf.org/en/Resource-Pages/IMF-API [C] | SDMX 2.1/3.0 ; Swagger sur portal.api.imf.org ; nécessité d'une clé **contradictoire** [S] | Réutilisation, dérivés et redistribution permis avec attribution ; **usage commercial sur permission** [C, imf.org/en/about/copyright-and-terms] | Pays | 1948+ [D] | Mensuelle à semestrielle | MVP (national : WEO) | M |
| FMI Article IV 2026 | FMI | imf.org/en/news/articles/2026/06/30/pr26233-... [C] | PDF | © FMI | Pays | 30/06/2026 | Annuelle | Référence | — |
| **Budget de l'État** | Ministère du Budget | budget.gouv.cd/exercice-2025/ [C] | **PDF** mensuels : exécution au format FMI, fonctions, **« charges transférées par province »** | « © 2024 Ministère du Budget », aucune licence [C] | National + **transferts par province** | 2019-2025 ; PLF 2027 | Mensuelle | P2 (MVP si l'extraction est faisable) | É |
| Ministère du Plan | Plan | plan.gouv.cd [C] | Page Statistiques quasi vide | « Tous droits réservés » [C] | — | — | — | Veille | É |
| UNCTADstat | CNUCED | unctadstat.unctad.org/EN/About.html [C] | Data Hub (API non trouvée) | CC BY 3.0 IGO [C] | Pays | — | Régulière | Plus tard | M |
| UN Comtrade | UNSD | comtradedeveloper.un.org [C] | **Clé** (gratuit : 500 appels/jour [C]) | **Rediffusion brute restreinte** (Premium Pro) [S] | Pays (données miroir) | 1962+ | Continue | Plus tard (agrégats) | M |
| BAD Open Data for Africa (INS) | BAD | drcongo.opendataforafrica.org (**403**) | — | Non vérifiée | — | — | — | Plus tard | — |
| Maddison Project 2023 | Univ. de Groningue | rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023 [C] | XLSX/DTA | **CC BY 4.0** [C] | Pays | Long terme | Irrégulière | P2 (histoire économique) | F |

> **PIB provincial** : aucune source officielle de PIB par province n'a été trouvée **[D]**. Proxys possibles : luminosité nocturne VIIRS (§2.8), consommation ECVM, transferts budgétaires. Il faudra les étiqueter comme « indicateurs indirects ».

### 2.5 Monnaie et prix

| Source | Producteur | URL | Accès | Licence / redistribution | Granularité | Période | Fréquence | Prio. | Diff. |
|---|---|---|---|---|---|---|---|---|---|
| **Banque centrale du Congo** | BCC | bcc.cd/statistiques [C] | Tableaux de bord avec **export CSV/XLSX** ; « API BCC » mentionnée mais **non documentée** [C/D] ; bulletin mensuel (dernier : oct. 2026, publié le 15/11/2026) ; rapport annuel 2024 [C] | Reproduction à des fins d'information, d'étude ou de recherche avec citation ; **usage commercial interdit ; extraction massive, crawling, scraping et rediffusion automatisée interdits** [C, bcc.cd/mentions-legales] | National ; IPC Kinshasa | IPC depuis déc. 2011 [C] | Hebdomadaire, mensuelle | **MVP** (téléchargement **manuel** des séries clés) | É (juridique) |
| IPC de l'INS | INS (republié par la BCC) | bcc.cd/statistiques/secteur-reel/inflation [C] | CSV/XLSX via la BCC | Conditions BCC | National, Kinshasa ; 12 fonctions COICOP | 2011+ | Hebdomadaire, mensuelle | MVP | M |
| FMI IFS (taux de change, monnaie) | FMI | voir §2.4 | SDMX | Voir §2.4 | Pays | — | Mensuelle | **MVP** (alternative licite à la BCC) | M |
| Prix alimentaires du PAM | PAM VAM | HAPI `food-prices` [C] ; DataBridges (OAuth) [C, github.com/WFP-VAM/DataBridgesAPI] | API | Sur HDX : CC BY-IGO [S] | **Marché (point) → province** | 2007+ [D] | Mensuelle | **MVP** | M |
| BM prix alimentaires et taux de change mensuels | BM | Microdata Library, accès « open » [C] | CSV | Open (redistribuable) [C] | Marché [D] | — | Mensuelle | P2 | M |

### 2.6 Emploi

| Source | Producteur | URL | Accès | Licence | Granularité | Période | Fréquence | Prio. | Diff. |
|---|---|---|---|---|---|---|---|---|---|
| ILOSTAT | OIT | ilo.org/rights-and-permissions [C] ; SDMX `sdmx.ilo.org/rest` [S] | SDMX, en vrac | **CC BY 4.0 pour les jeux publiés depuis le 03/05/2023** ; jeux antérieurs non automatiquement sous CC [C] | Pays (souvent modélisé) | — | Continue | P2 | F |
| ECVM 2024 (module emploi) | INS | PDF de l'ECVM [C] | PDF | Aucune affichée | 26 provinces [D, à confirmer selon les tableaux] | 2024 | — | P2 | É |
| Enquête 1-2-3 (phase 1 emploi) | INS | datacatalog.ihsn.org/catalog/9258 [C] | Microdonnées (Anvers) | Citation | Province (2012) | 2005, 2012 | — | P2 | M |
| EDS 2023-24 (emploi des femmes et des hommes) | DHS | API | Citation | 26 provinces | 2023-24 | — | P2 | F |
| BM HFPS Est-RDC 2025 | BM | Microdata Library, « Public use » [C] | Sur inscription | PUF : non redistribuable [C] | Est (Nord et Sud-Kivu, Ituri) [D] | 2025 | Vagues | Plus tard | M |

### 2.7 Agriculture et alimentation

| Source | Producteur | URL | Accès | Licence | Granularité | Période | Fréquence | Prio. | Diff. |
|---|---|---|---|---|---|---|---|---|---|
| FAOSTAT | FAO | fao.org/contact-us/terms/db-terms-of-use/en/ [C] ; nouveau portail développeurs (13/04/2026) [C] | API JSON/CSV (jeton de 60 min [S]) ; téléchargement en vrac sans clé [S] | **CC BY 4.0** sauf mention contraire [C] | Pays | 1961+ | Annuelle | P2 | F |
| FAO DIEM | FAO | data-in-emergencies.fao.org (JS) | Microdonnées sur microdata.fao.org | « For research and statistical purposes » [S] | adm1/adm2 [S] | 2020+ [D] | Par vague | P2 (agrégats) | M |
| **IPC (phases d'insécurité alimentaire)** | IPC / CadreHarmonisé (FAO, PAM, cluster SA) | ipcinfo.org (**403**) ; via **HAPI `food-security`** [C] | API HAPI | Licence du jeu source à vérifier [D] | adm1/adm2 | Par analyse | 1-2 fois/an | **MVP** | M |
| Prix du PAM | voir §2.5 | | | | | | | MVP | M |
| FAO GAUL 2024/2025 | FAO | fao.org/agroinformatics/.../global-gaul-new-2024-release (non lue) | SHP | CC BY 4.0 avec conditions par pays [S] | adm1/adm2 | 2024 | — | Plus tard (contrôle seulement) | M |
| CHIRPS / ERA5 (saisons agricoles) | voir §2.9 | | | | | | | P2 | M |

### 2.8 Mines et énergie

| Source | Producteur | URL | Accès | Licence / redistribution | Granularité | Période | Fréquence | Prio. | Diff. |
|---|---|---|---|---|---|---|---|---|---|
| **ITIE-RDC** | ITIE-RDC | itierdc.net/rapports/ ; itierdc.net/donnees/ [C] | PDF (rapport 2023 publié le 31/12/2025) ; Excel (bénéficiaires effectifs) ; 280 contrats en PDF (datawarehouse.ctcpm.cd) | « © 2026 ITIE-RDC. Tous droits réservés » [C] | Entreprise, projet ; transferts infranationaux dans les rapports [D] | 2010-2023 | Annuelle (décalage d'environ 2 ans) | P2 | É |
| **Base EITI mondiale** | Secrétariat international de l'EITI | eiti-database.eiti.org [C] (lancée le 03/09/2026) | Datasette : export CSV/JSON, API | Politique de données ouvertes : « preferably CC BY 4.0 », **pas de licence explicite sur les données** [C, eiti.org/documents/eiti-open-data-policy] | Entreprise, projet, pays | « Latest data from 2021 » [C, page pays] | Annuelle | **MVP** (indicateur national) / P2 | M |
| Ministère des Mines : statistiques minières | Ministère des Mines | mines.gouv.cd [C] | **PDF** (2022 à T3 2026) | Annoncées « téléchargeables librement au format ouvert », mais pied de page « Tous droits réservés » [C] | Province ? [D] | 2022-2026 | Trimestrielle, annuelle | P2 | É |
| CAMI (cadastre minier) | CAMI | cami.cd [C] ; portails Landfolio/Flexicadastre **hors ligne** (500/404, pas de réponse) [C] | Aucun portail public fonctionnel | © CAMI | Titre minier (polygone) | — | — | Plus tard | É |
| **IPIS : sites miniers artisanaux** | IPIS vzw | ipisresearch.be/home/maps-data/open-data/ [C] | CSV avec dictionnaire (formulaire de 3 questions) ; webmap v6 | **ODC-By 1.0** : « Source: IPIS – International Peace Information Service vzw » [C] | Point (site), est et sud-est | Visites depuis 2009 | Plusieurs fois par an | **MVP** (nombre de sites par province, est) | M |
| USGS Minerals Yearbook | USGS | usgs.gov/centers/national-minerals-information-center/congo-kinshasa [C] | PDF 1994-2024 ; XLSX 2002-2022 | **Domaine public US** [C] | Pays | 1994-2024 | Annuelle (décalée) | P2 | M |
| BM/ESMAP Tracking SDG7 | BM, AIE, IRENA, OMS, UNSD | trackingsdg7.esmap.org (**403**) | Téléchargement | CC BY 4.0 [D] | Pays | — | Annuelle | P2 | F |
| Global Power Plant Database | WRI | github.com/wri/global-power-plant-database [R] | CSV | CC BY 4.0 [R] ; **non maintenue depuis 2022** | Point | ≤ 2021 | Arrêtée | Plus tard | F |
| EDS : électricité des ménages | DHS | HC_ELEC_H_ELC [C, identifiant contrôlé] | API | Citation | 26 provinces | 2023-24 | — | **MVP** | F |

### 2.9 Environnement, forêts et climat

| Source | Producteur | URL | Accès | Licence | Granularité | Période | Fréquence | Prio. | Diff. |
|---|---|---|---|---|---|---|---|---|---|
| **Hansen Global Forest Change v1.12** | UMD / Google / USGS / NASA | storage.googleapis.com/earthenginepartners-hansen/GFC-2024-v1.12/download.html [C] | GeoTIFF par tuile de 10° ; Earth Engine | **CC BY 4.0** ; crédit « Source: Hansen/UMD/Google/USGS/NASA » [C] | 30 m → **calcul zonal par province** dans l'ETL | Pertes 2001-2024 | Annuelle | **MVP** | M (volume raster) |
| Global Forest Watch / Global Nature Watch | WRI | globalnaturewatch.org/terms/ [C] (globalforestwatch.org redirige en 301) | Data API avec **clé obligatoire** [C] ; doc en JS | Licence propre à chaque jeu [C] ; statistiques par admin probablement sur **GADM** [D] | admin GADM | 2001+ | Annuelle | P2 (contrôle croisé) | M |
| JRC TMF (forêts tropicales humides) | CCR, Commission européenne | forobs.jrc.ec.europa.eu/TMF (**indisponible**) | GeoTIFF, Earth Engine | « Free of charge… without restriction of use » [R] | 30 m | 1990-2025 [R] | Annuelle | P2 | M |
| CHIRPS v2 → v3 | UCSB CHC | chc.ucsb.edu/data/chirps [C] | GeoTIFF/NetCDF | **Domaine public (CC0)** [C] | 0,05° | 1981-présent ; **v2 arrêtée après déc. 2026** → v3 | Pentadaire, mensuelle | P2 | M |
| ERA5 (Copernicus CDS) | ECMWF / C3S | cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels [C] | API `cdsapi` : compte, jeton, **acceptation manuelle des conditions de chaque jeu** [C] | **CC BY 4.0 depuis le 02/07/2025** [C, forum.ecmwf.int/t/.../13464] | 0,25°, horaire | 1940-présent | Quotidienne | P2 | M |
| TerraClimate | Climatology Lab | climatologylab.org/terraclimate.html [C] | NetCDF, THREDDS | **CC0** [C, catalogue GEE] | ~4 km, mensuel | 1958-2024 | Annuelle | Plus tard | M |
| NASA POWER | NASA LaRC | power.larc.nasa.gov/docs/services/api/ [C] | API REST sans clé | Non énoncée (domaine public [D]) ; citation obligatoire [C] | 0,5° [D] | — | Quotidienne | Plus tard | F |
| WorldClim 2.1 | worldclim.org | worldclim.org/data/worldclim21.html [C] | GeoTIFF | **Aucune licence**, « © worldclim.org », « for use in research » [C] | 30″-10′ | Normales 1970-2000 | Statique | **Agrégats ou liens seulement** | — |
| VIIRS Nighttime Lights | EOG, Colorado School of Mines | eogdata.mines.edu/products/vnl/ [C] | GeoTIFF (compte probable [D]) | **CC BY 4.0** avec mention imposée et logo sur les grands formats [C, EOG_products_CC_License.pdf] | 15″ (~500 m) | 2012+ | Mensuelle, annuelle | **MVP** (proxy économique) | M |
| OSFAC, CAFI, Ministère de l'Environnement, ICCN, ACE | Divers | — | — | **Non vérifiés** | — | — | — | Plus tard | — |

### 2.10 Infrastructures et transports

| Source | Producteur | URL | Accès | Licence | Granularité | Période | Fréquence | Prio. | Diff. |
|---|---|---|---|---|---|---|---|---|---|
| OpenStreetMap (Geofabrik) | Contributeurs OSM | download.geofabrik.de/africa/congo-democratic-republic.html [C] | PBF (400 Mo), SHP, GPKG, MBTiles | **ODbL 1.0** : une base dérivée publiée reste sous ODbL ; une « œuvre produite » (carte, tuiles) peut avoir sa propre licence, avec attribution [C, osmfoundation.org/wiki/Licence/Licence_and_Legal_FAQ] | Vecteur | Courant | Quotidienne | P2 (fond de carte : MVP) | M |
| HOT Export Tool / Tasking Manager | HOT | export.hotosm.org (JS) ; doc Raw Data API en 404 | — | ODbL | — | — | — | Plus tard | M |
| GRIP4 (routes) | PBL / GLOBIO | globio.info/download-grip-dataset [C] | SHP/GDB ; densité à 5′ | **CC0** [C] | Vecteur | ~2018 [D] | Statique | P2 | F |
| GRID3 : routes et surface de friction | GRID3 | grid3.org/geospatial-data-drc [C] | Hub | CC BY 4.0 [R] | Vecteur, raster | Janv. 2026 | — | P2 (accessibilité aux soins) | M |
| HydroRIVERS / HydroSHEDS | WWF / McGill | hydrosheds.org/products/hydrorivers [C] | SHP/GDB | Libre « scientific, educational and commercial use » [C] | 15″ | Statique | — | P2 (fond de carte) | F |
| OurAirports | OurAirports | ourairports.com/data/ [C] | CSV | **Domaine public** [C] | Point | Courant | Quotidienne | Plus tard | F |
| Logistics Cluster | PAM | logcluster.org/en/ops/cod (vide) | Cartes PDF | Non vérifiée | — | 2018-2023 [R] | — | Liens seulement | — |
| EDS : eau, assainissement, électricité | DHS | WS_SRCE_H_IMP, WS_TLET_H_IMP, HC_ELEC_H_ELC [C] | API | Citation | 26 provinces | 2023-24 | — | **MVP** | F |

### 2.11 Humanitaire et déplacements

| Source | Producteur | URL | Accès | Licence | Granularité | Période | Fréquence | Prio. | Diff. |
|---|---|---|---|---|---|---|---|---|---|
| **HDX (CKAN)** | OCHA Centre for Humanitarian Data | docs.humdata.org/about/data-licenses [C] | API CKAN ; pages web en 403 pour les robots | 9 options de licence (CC BY-IGO, CC BY, CC BY-SA, ODbL, ODC-BY, PDDL, CC0, Multiple, Other) → **à contrôler jeu par jeu** [C] | Variable | — | — | **MVP** | F |
| **HDX HAPI** | OCHA | hdx-hapi.readthedocs.io [C] ; docs.humdata.org/build/hdx-apis/hapi/available-data [C] | API REST ; **`app_identifier` obligatoire** ; ~1 requête/s ; **10 000 lignes max par appel** [C, hapi-terms-of-service] | Licence du jeu source [D] | **adm0/1/2** | Ex. conflits depuis 1997 | Quotidienne | **MVP** | F |
| OIM DTM | OIM | dtmapi.readthedocs.io [C] (dtm.iom.int en 403) | API v3 ; **clé d'abonnement personnelle** (dtm-apim-portal.iom.int) [C] | Non trouvée [D] | **adm0/1/2** (PDI) [C] | Par vague | Par vague | **MVP** (via HAPI si possible) | M |
| HCR (UNHCR) | HCR | api.unhcr.org/docs/refugee-statistics.html [C] | API sans clé (partie lue) ; CSV avec `download=true` | CC BY 4.0 [S] ; portail opérationnel data.unhcr.org : CC BY 4.0 sauf mention [C] | Pays ; démographie infranationale partielle [C] | 1951+ | Semestrielle | P2 | F |
| OCHA FTS | OCHA | api.hpc.tools/docs/v1/ [C] | API ouverte ; Basic Auth facultatif | Non trouvée [D] | Pays, plan | 1999+ [D] | Continue | P2 | F |
| ReliefWeb API v2 | OCHA | apidoc.reliefweb.int [C] | **`appname` pré-approuvé obligatoire** [C] | CGU ReliefWeb ; droits aux sources [C] | Documents | — | Continue | P2 (fil documentaire) | M |
| HNO / HRP RDC (besoins humanitaires) | OCHA | Via HAPI `humanitarian-needs` [C] | API | Jeu source [D] | adm1/adm2 | Annuelle | Annuelle | P2 | F |
| GRID3 : PDI et retournés | GRID3 | grid3.org/geospatial-data-drc [C] | Hub | CC BY 4.0 [R] | — | Juin 2026 | — | P2 | M |

### 2.12 Conflits et sécurité

| Source | Producteur | URL | Accès | Licence / redistribution | Granularité | Période | Fréquence | Prio. | Diff. |
|---|---|---|---|---|---|---|---|---|---|
| **UCDP GED v26.1** | Université d'Uppsala | ucdp.uu.se/downloads/ [C] ; ucdp.uu.se/apidocs/ [C] | CSV/Excel ; API avec **jeton sur demande** (5 000 requêtes/jour) ; API en maintenance lors de la lecture [C] | **CC BY 4.0** [C] | Point (événement) → agrégation par province | 1989-2025 [D] | Annuelle + « Candidate » mensuelle | **MVP** (source ouverte principale) | F |
| **ACLED** | ACLED | acleddata.com/eula [C] ; /contentusage [C] ; /attributionpolicy [C] ; /myacled-faqs [C] | API réservée au niveau « Research » (OAuth/cookie) ; niveau « Open » sans API [C] | **Interdit** : reproduire, republier, redistribuer, créer des dérivés ; « not sufficient… made available through the Licensee's own dashboard » ; pas de « functional substitute » ; non commercial ; scraping interdit [C] | Point | 1997+ | Hebdomadaire | **Agrégats non réversibles + confirmation écrite d'ACLED**, sinon liens | É (juridique) |
| ACLED agrégé sur HDX / HAPI | OCHA (source ACLED) | HAPI `conflict-events` [C] | API | Les conditions d'ACLED prévalent [D] | adm1/adm2, mensuel | 1997+ | Hebdomadaire [R] | Idem ACLED | É |
| Kivu Security Tracker | GEC / HRW | kivusecurity.org [C] : page WordPress vide | — | — | Données intégrées à ACLED (4 681 événements, janv. 2018-nov. 2023) [C] | 2018-2023 | **Arrêté** | Non | — |
| GDELT | GDELT Project | Non vérifié | — | — | Géocodage imprécis [D] | — | — | Non recommandé | — |

### 2.13 Gouvernance et élections

| Source | Producteur | URL | Accès | Licence | Granularité | Période | Fréquence | Prio. | Diff. |
|---|---|---|---|---|---|---|---|---|---|
| **CENI** | CENI | bosolo.ceni.cd [C] | Interface jQuery, **sans export en masse** ; carto.ceni.cd et cartographie.ceni.cd ne répondent pas [C] | **Aucune licence affichée** [C] | Province, circonscription, site, **bureau de vote** | 2023 (+ partielles de déc. 2024) ; 2006/2011/2018 introuvables en ligne [C] | Électorale | Plus tard (**prudence**) | É |
| Budget, ITIE, FMI | voir §2.4 et §2.8 | | | | | | | | |
| Indicateurs de gouvernance (WGI BM, Mo Ibrahim, etc.) | Divers | **Non vérifiés** dans cette mission | — | — | Pays | — | — | Plus tard | — |

> **Prudence CENI** : les résultats de 2018 et de 2023 sont contestés. Le portail ne montre que des résultats provisoires ou partiels **[C]**. Tout affichage doit être marqué « résultats publiés par la CENI » et signaler les contestations. **Aucun croisement avec des données ethniques.**

### 2.14 Géographie et cartographie (limites administratives)

| Source | Producteur | URL | Accès | Licence / redistribution | Granularité | Période | Prio. | Diff. |
|---|---|---|---|---|---|---|---|---|
| **COD-AB RDC** | OCHA ; GRID3 / MSPHP / OMS | voir §2.1 | CKAN | **CC BY-IGO** [C] | adm0-2 | 2026 | **MVP (référentiel)** | F |
| geoBoundaries COD (gbOpen) | William & Mary geoLab | geoboundaries.org/api/current/gbOpen/COD/ADM1/ [C] | API sans clé | **ODbL 1.0** (source OSM et Wambacher) [C] | ADM1 = **26 unités** | 2017 | Contrôle seulement | F |
| **GADM** | GADM | gadm.org/license.html [C] | GPKG/SHP | **« Redistribution or commercial use is not allowed without prior permission »** [C] | ADM0-3+ | — | **Exclu** | — |
| Natural Earth | NACIS | naturalearthdata.com/about/terms-of-use/ [C] | SHP | **Domaine public** [C] | 1:10 M | — | Fond de carte, vue monde | F |
| RGC (Référentiel géographique commun) | RDC / partenaires | rgc.cd [R] : aucune donnée visible | — | Inconnue | Localités | — | Veille | É |
| GRID3 : localités, établissements humains | GRID3 | grid3.org/geospatial-data-drc [C] | Hub | CC BY 4.0 [R] | Point, emprise | v10.0 déc. 2026 ; emprises v4.0 juil. 2026 | P2 | M |
| DHS SDR (limites d'enquête) | ICF | voir §2.2 | — | ODbL [C] | Régions d'enquête | — | MVP (jointure EDS) | F |

> **Découpage administratif** : passage de **11 à 26 provinces en 2015**. Les séries anciennes (EDS 2007, MICS 2010, en partie l'EDS 2013-14) sont en 11 provinces. Il faut une **table de correspondance 11 ↔ 26** versionnée et une gestion explicite des ruptures. Les P-codes de la COD-AB 2026 suivent le format `COD.001` ; l'ancien code reste dans `adm1_srcid` (constat du prototype).

### 2.15 Histoire, ethnographie et langues

| Source | Producteur | URL | Accès | Licence / redistribution | Granularité | Période | Prio. | Diff. |
|---|---|---|---|---|---|---|---|---|
| **SlaveVoyages : Trans-Atlantic, Intra-American** | Rice University et consortium | legacy.slavevoyages.org/blog/legal [C] ; /downloads-trans-atlantic [C] | CSV, SPSS (pas d'API publique documentée [C]) | Données historiques : **domaine public** ; données imputées (marquées d'un astérisque) et Estimates : **CC BY-NC 3.0 US** [C]. **Contradiction** : la FAQ classe tout en BY-NC [C] → traiter comme **CC BY-NC** | Voyage, port, région d'embarquement (« West Central Africa and St. Helena ») | ~1514-1866 [D] | **MVP histoire** (agrégats par port et décennie) | M |
| SlaveVoyages : African Origins | Idem | /downloads-african-origins [C] | CSV (91 491 personnes) | Idem [D] | Individu nommé | Après 1807 | P2 (mémoire, avec précaution) | M |
| SlaveVoyages : océan Indien | Idem | /updated-website [C] | **Non publié** | — | — | — | Veille | — |
| **D-PLACE / Ethnographic Atlas** | MPI-EVA / D-PLACE | github.com/D-PLACE/dplace-cldf [C] ; dplace-dataset-ea [C] | CLDF (GitHub, Zenodo) | **CC BY-NC 4.0** [C] | Société (point, glottocode) | ~1850-1950 [D] | P2 (patrimoine) | M |
| Carte de Murdock (1959), numérisation de Nunn | N. Nunn | nathannunn.arts.ubc.ca/data/ (**bloqué**) | Shapefile | **Aucune licence vue** → droits réservés [D] | Polygone ethnique | 1959 | Lien seulement | — |
| **Glottolog 5.4** | MPI-EVA | glottolog.org/glottolog/glottologinformation [C] ; /meta/downloads [C] | CSV, CLDF (Zenodo) | **CC BY 4.0** [C] | Langue (point) | Actuel | **MVP histoire et culture** | F |
| WALS | MPI-EVA | wals.info [C] | CLDF | **CC BY 4.0** ; projet clos [C] | Langue | 2013 | Plus tard | F |
| Grollemund et al. 2015 (phylogénie bantoue) | Phlorest | github.com/phlorest/grollemund_et_al2015 [C] | GitHub | **CC BY 4.0** [C] | Langue (arbre) | — | P2 (expansion bantoue) | M |
| Ethnologue | SIL | ethnologue.com (**403**) | Abonnement | Propriétaire [D] | Langue | — | **Exclu** | — |
| ALAC / Atlas linguistique du Zaïre | ACCT / CERDOTOLA | — | Imprimé | Droits de l'éditeur [D] | Langue | 1983, 2010 | Citation | É |
| **Archives africaines** (SPF Affaires étrangères → Archives de l'État, AGR2) | Archives de l'État en Belgique | diplomatie.belgium.be/fr/archives/sections-et-collections/archives-africaines [C] ; search.arch.be | Sur place ; numérisations partielles, consultables après identification [C, PDF des fonds transférés 2022] | Publication soumise à **autorisation préalable** [R] | Dossier | 1885-1962 | Liens | É |
| AfricaMuseum (MRAC Tervuren) | MRAC | africamuseum.be/en/legal/data_policy [C] ; archives.africamuseum.be | ~7 000 descriptions en ligne ; ~200 000 scans non publiés [C] | **CC BY-NC-SA 2.0 BE** ; commercial sur accord écrit [C] | Fonds, objet | XIXe-XXe s. | Liens, quelques images NC | É |
| Atlas général du Congo (ARSOM) | ARSOM / KAOW | kaowarsom.be/en/digital-library/atlas-du-congo-maps [C] | ~34 planches JPG | **CC BY-NC-ND 4.0** (publications ; application aux cartes non explicite) [C] | Planche | ~1948-1960 | P2 (affichage sans modification) | F |
| KBR | Bibliothèque royale | kbr.be/en/reproduction-and-copyright-regulations/ [C] | Sur commande | Autorisation requise, mention « KBR » + cote [C] | Document | — | Liens | É |
| Bulletin officiel (EIC, Congo belge) | HathiTrust | onlinebooks.library.upenn.edu/webbin/who/Belgian%20Congo [C] | Accès complet mondial (1886, 1908 et suivants) [C] | Domaine public [D] | Texte | 1886+ | P2 | É |
| Rapports annuels sur l'administration de la colonie (aux Chambres) | Chambre des représentants | lachambre.be (PDF > 10 Mo non lus) [R] ; HathiTrust : **accès limité aux États-Unis** [C] | PDF | Document parlementaire [D] | Province, district [D] | 1908-1959 | P2 (référence historique) | É |
| Annuaire statistique de la Belgique et du Congo belge ; Bulletin mensuel des statistiques du Congo belge | État belge | loc.gov/item/49036129 [R] ; cageweb.be [R] | Imprimé ; aucune version libre trouvée | — | Province, district | 1912-1959 | Plus tard | É |
| Enquête démographique par sondage 1955-1957 (Romaniuk) | Congo belge | Fascicules par district [R] | Imprimé ; **pas de microdonnées** | — | District | 1955-57 | P2 (référence historique) | É |
| IPUMS International | Univ. du Minnesota | international.ipums.org/international-action/sample_details [C] | — | — | **Aucun échantillon RDC** [C] | — | Non | — |
| Cagé & Rueda (missions 1903) | AEA / openICPSR | doi 10.3886/E113619V1 [R] | ZIP | CC BY [D] | Station missionnaire | 1903 | Plus tard | M |
| HYDE 3.4 | Univ. d'Utrecht / PBL | public.yoda.uu.nl [R] | Grilles | CC BY 4.0 [R] | Grille 5′ | -10000 à 2023 | Plus tard | M |
| Clio-Infra | KNAW-HuC | clio-infra.eu → page de fermeture [C] | — | ? | Pays | — | Non | — |
| Joshua Project | Frontier Ventures | joshuaproject.net/help/terms [C] | CSV, API | Non commercial, révocable, finalité missionnaire [C] | Peuple × pays | — | **Exclu** | — |
| CIA World Factbook | CIA | cia.gov (adieu publié le 04/02/2026) [R] | Archives figées | Domaine public US [D] | Pays | ≤ 2026 | Non (arrêté) | — |
| Archives nationales de la RDC (ARNACO → INACO) | RDC | Aucun catalogue en ligne [R] | Sur place | — | — | — | Partenariat | É |

---

### 2.16 Tableau de synthèse priorisé

Colonne « Redist. » :
- **Oui** : republication brute permise ;
- **SA** : partage à l'identique ;
- **NC** : non commercial ;
- **Agr.** : agrégats seulement ;
- **Lien** : liens seulement ;
- **?** : à clarifier.

| # | Source | Domaine | Licence | Redist. | Granularité utile | Prio. | Diff. | Vérif. |
|---|---|---|---|---|---|---|---|---|
| 1 | COD-AB RDC (OCHA) | Géo | CC BY-IGO | Oui | adm1/adm2 | **MVP** | F | C |
| 2 | COD-PS RDC (OCHA) | Démographie | CC BY-IGO | Oui | adm1/adm2 | **MVP** | F | C |
| 3 | EDS-RDC 2023-24 (API DHS) | Santé, démographie, éducation, conditions de vie | Citation (API) ; microdonnées interdites | Agr. (indicateurs API) | 26 provinces | **MVP** | F | C |
| 4 | EDS 2013-14 / 2007 (API DHS) | Idem | Idem | Agr. | 11 (+26 partiel) | **MVP** | M | C |
| 5 | WorldPop Global2 R2025A | Démographie | CC BY 4.0 | Oui | 100 m → province | **MVP** | M | C |
| 6 | WorldPop / GRID3 WOPR v5.0 | Démographie | CC BY 4.0 [D] | Oui [D] | Province, ZS | **MVP** | M | R/D |
| 7 | GRID3 : établissements, ZS, AS | Santé, géo | CC BY 4.0 [R] | Oui [R] | Point, ZS | **MVP** | M | C/R |
| 8 | ECVM 2024 (INS) | Pauvreté, conditions de vie | Aucune affichée | Agr. (citation des chiffres) [D] | 26 provinces | **MVP** | É | C |
| 9 | Banque mondiale WDI | Économie, cadre national | CC BY 4.0 (+ exceptions) | Oui | Pays | **MVP** | F | C |
| 10 | FMI (SDMX) | Macroéconomie, monnaie | Attribution ; commercial sur permission | Oui (non commercial) | Pays | **MVP** | M | C |
| 11 | BCC (IPC, change) | Prix, monnaie | Étude/recherche ; **scraping interdit** | ? (manuel + citation) | National, Kinshasa | **MVP** | É | C |
| 12 | HDX HAPI (IPC, prix PAM, PDI, besoins) | Humanitaire, alimentation | Selon le jeu source | Oui / ? | adm1/adm2 | **MVP** | F | C |
| 13 | OIM DTM | Déplacements | Non trouvée | ? | adm1/adm2 | **MVP** | M | C/D |
| 14 | UCDP GED | Conflits | CC BY 4.0 | Oui | Point → province | **MVP** | F | C |
| 15 | Malaria Atlas Project | Santé | CC BY 3.0 | Oui | admin1, 5 km | **MVP** | M | C |
| 16 | Hansen GFC v1.12 | Forêts | CC BY 4.0 | Oui | 30 m → province | **MVP** | M | C |
| 17 | VIIRS VNL (EOG) | Économie (proxy) | CC BY 4.0 + mention | Oui | 500 m → province | **MVP** | M | C |
| 18 | IPIS sites miniers | Mines | ODC-By 1.0 | Oui | Point → province (est) | **MVP** | M | C |
| 19 | OMS GHO | Santé (national) | CC BY 4.0 / politique OMS | Oui (non commercial) | Pays | **MVP** | F | C |
| 20 | ONU WPP 2024 | Démographie (national) | CC BY 3.0 IGO [S] | Oui | Pays | **MVP** | F | C/S |
| 21 | Glottolog | Langues | CC BY 4.0 | Oui | Point | **MVP (histoire)** | F | C |
| 22 | SlaveVoyages | Traite | DP + CC BY-NC 3.0 US | NC | Port, région | **MVP (histoire)** | M | C |
| 23 | Natural Earth | Fond de carte | Domaine public | Oui | 1:10 M | MVP | F | C |
| 24 | EITI (base mondiale) | Mines, finances | « Preferably CC BY 4.0 » (non explicite) | ? | Entreprise, pays | P2 | M | C |
| 25 | ITIE-RDC | Mines, finances | Tous droits réservés | Agr. | Entreprise | P2 | É | C |
| 26 | Budget de l'État (transferts aux provinces) | Finances publiques | © ministère | Agr. [D] | Province | P2 | É | C |
| 27 | Statistiques du Ministère des Mines | Mines | Tous droits réservés | Agr. | ? | P2 | É | C |
| 28 | SNIS / DHIS2 | Santé | Compte requis | ? (convention) | ZS, AS | P2 | É | C |
| 29 | MICS 2010 / 2017-18 | Santé, enfance | Recherche ; microdonnées interdites | Agr. | 11 / 26 [D] | P2 | M | C/R |
| 30 | Enquête 1-2-3 2005/2012 | Pauvreté, emploi | Citation | Agr. | Province | P2 | M | C |
| 31 | FAOSTAT | Agriculture | CC BY 4.0 | Oui | Pays | P2 | F | C |
| 32 | ILOSTAT | Emploi | CC BY 4.0 (≥ 03/05/2023) | Oui | Pays | P2 | F | C |
| 33 | UIS | Éducation | **CC BY-SA 4.0** | SA | Pays | P2 | F | C |
| 34 | OSM / Geofabrik | Infrastructures | **ODbL** | SA | Vecteur | P2 (fond de carte : MVP) | M | C |
| 35 | healthsites.io | Santé | **ODbL** | SA | Point | P2 | F | C |
| 36 | CHIRPS v3 | Climat | CC0 | Oui | 0,05° | P2 | M | C |
| 37 | ERA5 | Climat | CC BY 4.0 | Oui | 0,25° | P2 | M | C |
| 38 | JRC TMF | Forêts | Sans restriction [R] | Oui [R] | 30 m | P2 | M | R |
| 39 | GRIP4, HydroRIVERS | Infrastructures | CC0, libre | Oui | Vecteur | P2 | F | C |
| 40 | HCR, FTS, ReliefWeb | Humanitaire | CC BY 4.0 [S] ; ? ; CGU | Oui / ? | Pays | P2 | F/M | C/S |
| 41 | D-PLACE / EA | Ethnographie | **CC BY-NC 4.0** | NC | Société | P2 | M | C |
| 42 | Grollemund (bantou) | Langues | CC BY 4.0 | Oui | Langue | P2 | M | C |
| 43 | ARSOM Atlas du Congo | Histoire | **CC BY-NC-ND 4.0** | NC, sans modification | Planche | P2 | F | C |
| 44 | RGPH 1984 | Démographie historique | Aucune | Agr. | Zone, collectivité | P2 | É | C |
| 45 | Rapports coloniaux, enquête 1955-57 | Histoire | DP [D] | Agr. | District | P2 | É | R |
| 46 | Maddison 2023 | Histoire économique | CC BY 4.0 | Oui | Pays | P2 | F | C |
| 47 | USGS Minerals Yearbook | Mines | Domaine public | Oui | Pays | P2 | M | C |
| 48 | CENI | Élections | Aucune | Agr. (prudence) | Bureau de vote | Plus tard | É | C |
| 49 | AfricaMuseum, Archives de l'État, KBR | Archives | NC-SA / autorisation | Lien | Fonds | Plus tard | É | C |
| 50 | UN Comtrade | Commerce | Restreinte | Agr. | Pays | Plus tard | M | C/S |
| 51 | **ACLED** | Conflits | **CLUF propriétaire** | **Agr. non réversibles + accord écrit / Lien** | Point | Plus tard | É | C |
| 52 | **GADM** | Géo | **Non commercial, pas de redistribution** | **Exclu** | — | — | — | C |
| 53 | **IHME GBD** | Santé | **Pas de redistribution** | **Lien** | Pays | — | — | S |
| 54 | **WorldClim** | Climat | **Aucune** | Agr. / Lien | — | — | — | C |
| 55 | **Ethnologue, Joshua Project** | Langues, peuples | Propriétaire, missionnaire | **Exclu** | — | — | — | C/D |

### 2.17 Proposition des indicateurs provinciaux du MVP (30 + 5 en réserve)

Principes :
1. Granularité **26 provinces** (P-codes COD-AB 2026).
2. Une **source primaire** par indicateur, plus une source de contrôle quand elle existe.
3. Les licences permettent la publication des valeurs agrégées.
4. Les identifiants DHS ci-dessous ont été **contrôlés dans l'API le 28/12/2026** (requête `rest/dhs/indicators?indicatorIds=…`) [C].

   Deux identifiants testés ne sont **pas reconnus** et ont été écartés : `ML_ITNU_C_ITN` et `AN_ANEM_C_ANY`. Les bons codes pour l'usage des moustiquaires et l'anémie sont à rechercher via `/indicators`.
5. La disponibilité **provinciale effective** de chaque indicateur pour CD2023DHS reste à confirmer par une requête `breakdown=subnational` lors de l'implémentation de l'ETL **[D]**.

   **Confirmée le 2026-12-30** par une requête `breakdown=subnational` et une `breakdown=national`, sans clé
   (1 000 lignes par page suffisent : 703 et 25 lignes), mises en cache : les 20 identifiants DHS du tableau
   ont une valeur pour les 26 provinces, sauf `MA_AAFM_W_M2B` à Kinshasa. La réponse provinciale contient aussi
   les 6 anciennes provinces non découpées (sans `LevelRank`) ; libellés à corriger : Bas-Congo, Haut-Lomani,
   Lomani, Tanganyka. Mortalité des enfants : dix ans avant l'enquête par province, cinq ans préférés au
   national. Chargés dans les agrégats 1003, 3002, 4001 et 6002 (adaptateur `dhs.api`).

**Population et société (10)**

| # | Indicateur | Meilleure source provinciale | ID / méthode | Licence | Contrôle |
|---|---|---|---|---|---|
| P1 | Population totale | COD-PS RDC (projection 2024) | adm1 | CC BY-IGO [C] | WorldPop R2025A (CC BY 4.0), WOPR v5.0 |
| P2 | Densité (hab./km²) | Calculée : P1 / superficie COD-AB | ETL | CC BY-IGO | — |
| P3 | Structure par âge (part des 0-14 ans) | WorldPop R2025A, âge et sexe agrégés | ETL zonal | CC BY 4.0 [C] | COD-PS (ratios provinciaux) |
| P4 | Indice synthétique de fécondité | EDS 2023-24 | `FE_FRTR_W_TFR` [C] | Citation API DHS [C] | EDS 2013-14 |
| P5 | Âge médian au premier mariage (femmes 25-49 ans) | EDS 2023-24 | `MA_AAFM_W_M2B` [C] | Idem | — |
| P6 | Enfants avec acte de naissance | EDS 2023-24 | `CP_BREG_C_CRT` [C] | Idem | MICS 2017-18 |
| P7 | Alphabétisation des femmes | EDS 2023-24 | `ED_LITR_W_LIT` [C] | Idem | — |
| P8 | Alphabétisation des hommes | EDS 2023-24 | `ED_LITR_M_LIT` [C] | Idem | — |
| P9 | Taux net de fréquentation du primaire | EDS 2023-24 | `ED_NARP_B_BTH` [C] | Idem | UIS (national) |
| P10 | Personnes déplacées internes | OIM DTM (via HAPI `idps`) | adm1 | Licence DTM à confirmer [D] | GRID3 PDI v1.0 |

**Santé (13)**

| # | Indicateur | Meilleure source provinciale | ID / méthode | Licence | Contrôle |
|---|---|---|---|---|---|
| S1 | Mortalité néonatale | EDS 2023-24 | `CM_ECMR_C_NNR` [C] | Citation DHS | EDS 2013-14 |
| S2 | Mortalité infantile | EDS 2023-24 | `CM_ECMR_C_IMR` [C] | Idem | WDI (national) |
| S3 | Mortalité infanto-juvénile (< 5 ans) | EDS 2023-24 | `CM_ECMR_C_U5M` [C] | Idem | WDI, GHO |
| S4 | Enfants complètement vaccinés (8 antigènes) | EDS 2023-24 | `CH_VACC_C_BAS` [C] | Idem | WUENIC (national) |
| S5 | Retard de croissance (< 5 ans) | EDS 2023-24 | `CN_NUTS_C_HA2` [C] | Idem | MICS 2017-18 |
| S6 | Émaciation (< 5 ans) | EDS 2023-24 | `CN_NUTS_C_WH2` [C] | Idem | — |
| S7 | Accouchement assisté par du personnel qualifié | EDS 2023-24 | `RH_DELA_C_SKP` [C] | Idem | — |
| S8 | 4 consultations prénatales ou plus | EDS 2023-24 | `RH_ANCN_W_N4P` [C] | Idem | — |
| S9 | Contraception moderne (femmes en union) | EDS 2023-24 | `FP_CUSM_W_MOD` [C] | Idem | — |
| S10 | Ménages avec au moins une MII | EDS 2023-24 | `ML_NETP_H_ITN` [C] | Idem | MICS-Palu 2017-18 |
| S11 | Paludisme (incidence ou prévalence modélisée) | Malaria Atlas Project, tableaux admin1 | admin1 | CC BY 3.0 [C] | SNIS (si convention) |
| S12 | Établissements de santé pour 10 000 habitants | GRID3 établissements v10.0 / P1 | ETL (point dans polygone) | CC BY 4.0 [R] | healthsites.io (ODbL, contrôle seulement) |
| S13 | Nombre de zones de santé | GRID3 / COD-AB (ZS) | Comptage | CC BY 4.0 [R] / CC BY-IGO | — |

**Économie et conditions de vie (7)**

| # | Indicateur | Meilleure source provinciale | ID / méthode | Licence | Contrôle |
|---|---|---|---|---|---|
| E1 | Incidence de la pauvreté (seuil national) | **ECVM 2024** (tableaux provinciaux du rapport PDF) | Extraction PDF | **Aucune licence affichée** → publication des chiffres avec citation [D] | 1-2-3 2012 (série) |
| E2 | Population du quintile de richesse le plus bas | EDS 2023-24 | `HC_WIXQ_P_LOW` [C] | Citation DHS | — |
| E3 | Ménages avec électricité | EDS 2023-24 | `HC_ELEC_H_ELC` [C] | Idem | ECVM 2024 |
| E4 | Ménages avec source d'eau améliorée | EDS 2023-24 | `WS_SRCE_H_IMP` [C] | Idem | ECVM 2024 |
| E5 | Ménages avec assainissement amélioré | EDS 2023-24 | `WS_TLET_H_IMP` [C] | Idem | — |
| E6 | Perte de couvert arboré (ha/an) | Hansen GFC v1.12 × COD-AB | ETL zonal (`lossyear`) | CC BY 4.0 [C] | GFW (agrégats) |
| E7 | Luminosité nocturne moyenne (proxy d'activité) | VIIRS VNL v2.2 annuel × COD-AB | ETL zonal | CC BY 4.0 + mention EOG [C] | — |

**Réserve (5), à activer selon le temps et les licences**

| # | Indicateur | Source | Licence | Remarque |
|---|---|---|---|---|
| R1 | Population en phase IPC 3 ou plus | HAPI `food-security` | À vérifier [D] | Licence IPC à confirmer |
| R2 | Prix moyen d'un panier alimentaire (marchés PAM) | HAPI `food-prices` | CC BY-IGO [S] | Couverture des marchés inégale selon les provinces |
| R3 | Événements violents et décès (par an) | UCDP GED v26.1 | CC BY 4.0 [C] | Préférer UCDP à ACLED (licence) |
| R4 | Nombre de sites miniers artisanaux | IPIS | ODC-By 1.0 [C] | Est et sud-est seulement : signaler la couverture partielle |
| R5 | Transferts budgétaires aux provinces (rétrocession) | budget.gouv.cd (PDF) | © ministère [C] | Extraction PDF ; chiffres cités |

**Indicateurs nationaux d'accompagnement (non provinciaux)** :
- les 14 indicateurs WDI déjà présents dans le prototype (PIB, inflation, espérance de vie, etc.) ;
- l'IPC de la BCC/INS (téléchargement manuel) ;
- les agrégats du WEO (FMI) ;
- la population de l'ONU WPP.

L'interface doit les signaler comme « valeur nationale ».

---

## 3. Recommandations pour rdcdata.org

1. **Créer un registre des sources versionné (`sources` / `licences`) avant toute ingestion.** Champs :
   - identifiant, producteur, URL ;
   - licence SPDX ou texte ;
   - `redistribution` ∈ {brute, SA, NC, agrégats, lien} ;
   - mention d'attribution exacte ;
   - date de vérification et URL de preuve.

   *Justification* : les licences varient jeu par jeu sur HDX (9 options, docs.humdata.org/about/data-licenses) et à l'intérieur d'une même source (SlaveVoyages, OMS). L'attribution exigée diffère selon les producteurs (EOG, Hansen, IPIS, FMI, ACLED).
2. **Faire de l'API DHS la colonne vertébrale santé et société du MVP.** Utiliser `breakdown=subnational`, une clé gratuite (5 000 lignes par page) et la citation imposée. Jointure avec les limites du DHS SDR (ODbL) ou avec la COD-AB.

   *Justification* : licence de l'API sans clause anti-redistribution des agrégats [api.dhsprogram.com/html/terms.cfm] ; 26 provinces en domaines d'étude [microdata.worldbank.org/catalog/7852]. **Ne jamais stocker ni exposer de microdonnées** (dhsprogram.com/data/Terms-of-Use.cfm).
3. **Garder la COD-AB 2026 (CC BY-IGO) comme référentiel géographique unique.** Maintenir :
   - une table `area_crosswalk` (P-codes v01 ↔ 2026, `adm1_srcid`) ;
   - une table **11 ↔ 26 provinces**.

   *Justification* : métadonnées CKAN (6 p-codes ZS modifiés, contour différent) ; découpage de 2015. **Exclure GADM** (gadm.org/license.html). geoBoundaries (ODbL) ne sert qu'au contrôle.
4. **Isoler les couches à partage à l'identique (OSM, healthsites, geoBoundaries, UIS) dans une base ou un espace R2 séparé, avec licence affichée.** *Justification* : FAQ juridique de l'OSMF (bases collectives et dérivées) ; CGU de l'UIS (CC BY-SA 4.0). Cela évite de « contaminer » les autres jeux.
5. **ACLED : ne pas l'ingérer au MVP.** Utiliser **UCDP GED (CC BY 4.0)** pour les conflits. Si ACLED devient nécessaire, demander une **autorisation écrite** et ne publier que des agrégats non réversibles.

   *Justification* : CLUF §3.1, interdiction des tableaux de bord et des « functional substitutes » (acleddata.com/eula, /contentusage).
6. **BCC : aucun moissonnage automatique.** Téléchargement manuel des CSV/XLSX, documenté dans le registre. Le FMI (SDMX) sert de source automatisable pour le change et la monnaie. Demander une convention à la BCC.

   *Justification* : bcc.cd/mentions-legales.
7. **Sources nationales en PDF (ECVM, budget, mines, ITIE, annuaires) : pipeline « extraction PDF → vérification humaine → publication des chiffres avec citation et lien »**, sans rediffuser les PDF. Ouvrir en parallèle une **démarche de convention avec l'INS** (et le Ministère du Plan) pour une licence ouverte explicite et l'accès aux tableaux ECVM.

   *Justification* : aucune licence affichée et « Tous droits réservés » [C] ; site de l'INS inaccessible aux robots.
8. **Afficher plusieurs estimations de population** (COD-PS, WorldPop, ECVM/INS, ONU) avec leur méthode, au lieu d'un chiffre « officiel » unique.

   *Justification* : écart de 94,5 M (ECVM) contre 112,8 M (UNFPA), et absence de recensement depuis 1984.
9. **Calculer les indicateurs raster dans l'ETL (conteneur Python)** : Hansen, VIIRS, WorldPop, puis CHIRPS v3 et ERA5. Utiliser rasterstats ou exactextract sur la COD-AB et ne stocker dans D1 que les agrégats par P-code ; garder les rasters dans R2 uniquement s'ils sont redistribuables.

   *Justification* : licences CC BY 4.0 ou CC0 confirmées ; pas de PostGIS (contexte du projet).
10. **Histoire : séparer physiquement les données de « référence historique »** (base D1 dédiée) et porter la licence NC (SlaveVoyages imputé, D-PLACE, ARSOM) au niveau de chaque jeu.

    *Justification* : licences NC et NC-ND [C]. Pour les archives belges, privilégier les **liens** vers les institutions (autorisations préalables, CC BY-NC-SA du MRAC).
11. **Exclure Ethnologue, Joshua Project, IHME (hors liens), GADM et WorldClim brut.** Retirer le CIA Factbook comme source vivante, puisqu'il est arrêté.
12. **Anticiper les changements d'API dans les adaptateurs ETL :**
    - CHIRPS v2 → v3 ;
    - jeton UCDP ;
    - `appname` ReliefWeb ;
    - `app_identifier` HAPI ;
    - clé DTM ;
    - jeton WPP [S] ;
    - nouveau portail FMI ;
    - FAOSTAT (portail du 13/04/2026) ;
    - dépréciation possible de l'API GHO [S].

    Chaque adaptateur doit avoir un test de santé (« canari ») hebdomadaire via un Cron Trigger.
13. **Prévoir l'arrivée du RGPH-2** (dénombrement annoncé pour juillet 2027) dans le schéma : dimension `source_type` (recensement, enquête, modèle, administratif) et versionnement des P-codes.

---

## 4. Risques et points d'attention

| Risque | Gravité | Atténuation |
|---|---|---|
| **Licences mal appliquées** (ACLED, GADM, microdonnées DHS, MICS, BM, IHME, Comtrade) | Élevée | Registre des licences et revue avant chaque publication (validation par un agent) |
| **Absence de licence explicite des sources congolaises** (INS, ministères, CENI, ITIE-RDC) | Élevée | Ne publier que des chiffres cités ; démarche de convention ; avis juridique |
| **Interdiction de scraping de la BCC** | Moyenne | Téléchargement manuel ; FMI en alternative |
| Site de l'INS bloqué (Cloudflare 403) | Moyenne | Copies via le PNUD et la BM ; contact direct avec l'INS |
| **Incohérences démographiques** (94,5 M contre 112,8 M) | Élevée (crédibilité) | Afficher plusieurs estimations et les méthodes |
| Ruptures géographiques (11 → 26 provinces ; P-codes 2026) | Moyenne | Tables de correspondance versionnées |
| GRID3 et WOPR : licence vue seulement en [R]/[D] | Moyenne | Vérifier chaque fiche (data.grid3.org en JS, Columbia derrière un anti-robot) avant publication |
| ECVM : extraction PDF sujette aux erreurs | Moyenne | Double saisie ou contrôle par agent ; somme de contrôle avec les totaux nationaux |
| Sensibilité politique (élections, conflits, ethnies) | Élevée | CENI marquée « contestée » ; pas de croisement ethnie × politique ou conflit ; UCDP plutôt qu'ACLED |
| Domaines détournés (`rgph-rdc.org` → casino) | Moyenne (réputation et sécurité) | Liste de blocage d'URL ; vérification périodique des liens sortants |
| Sources mortes ou arrêtées (KST, CIA Factbook, GPPD, Clio-Infra, CHIRPS v2, Doing Business) | Faible à moyenne | Statut `archived` dans le registre |
| Accès sous condition (clés DTM, UCDP, ERA5, GFW, ReliefWeb ; OAuth PAM) | Faible | Secrets Cloudflare ; documentation par adaptateur |
| Licence NC incompatible avec un modèle économique futur | Moyenne | Isoler les jeux NC ; décider tôt du statut non commercial de rdcdata |

---

## 5. Questions ouvertes

1. **Statut juridique de la republication de chiffres tirés de PDF sans licence** (INS, ministères, CENI) en droit congolais et belge (droit *sui generis* des bases de données de l'UE si l'hébergement ou l'entité est européen) : il faut un avis juridique.
2. **rdcdata.org restera-t-il strictement non commercial ?** Cela conditionne l'usage des jeux NC, du FMI (commercial sur permission), de la BM API (CGU non commerciales) et de la politique de l'OMS.
3. **Licence effective de GRID3, de WOPR v5.0 et de la DTM** : à vérifier sur chaque fiche avant le MVP (pages non lisibles automatiquement).
4. **Disponibilité réelle, par province, de chaque indicateur DHS pour CD2023DHS** : une requête de contrôle unique au moment de l'ETL. Codes corrects pour l'usage des MII et l'anémie.
5. **Les tableaux provinciaux de l'ECVM 2024 couvrent-ils l'emploi et l'éducation ?** Le PDF a été lu par l'agent pour le cadrage ; le détail des tableaux reste à inventorier.
6. **Démarches institutionnelles** :
   - convention avec l'INS (licence ouverte, tableaux ECVM, projections provinciales) ;
   - accès en lecture au SNIS/DHIS2 ;
   - accord avec la BCC.
7. **ACLED** : faut-il le solliciter (accord écrit) ou y renoncer définitivement au profit d'UCDP ?
8. **Archives belges et MRAC** : partenariat pour les numérisations (~200 000 scans du MRAC non publiés) et licence plus ouverte ?
9. **Sources non vérifiées dans cette mission** :
   - OCC, ANAPI, DGDA, DGRAD, Cour des comptes, Observatoire congolais de la pauvreté ;
   - OSFAC, CAFI, ICCN, ACE ;
   - WGI et Mo Ibrahim, GIEWS, Afrobarometer ;
   - recensements administratifs de 1970 ;
   - FAO GAUL (page non lue) ;
   - UNICEF SDMX (403) ;
   - IPC (403).

   Elles sont à traiter dans une mission complémentaire.
10. **Domaine `rgph-rdc.org`** : faut-il signaler au Ministère du Plan que le lien de son site mène à un casino ?

---

## 6. Sources (URL réellement consultées)

### Lues (statut : lue)

**Sources nationales et enquêtes**

- https://dhsprogram.com/methodology/survey/survey-display-597.cfm
- https://www.dhsprogram.com/publications/publication-FR393-DHS-Final-Reports.cfm
- https://dhsprogram.com/data/dataset/Congo-Democratic-Republic_Standard-DHS_2023.cfm
- https://dhsprogram.com/data/Terms-of-Use.cfm
- https://api.dhsprogram.com/html/terms.cfm
- https://api.dhsprogram.com/html/introapi.cfm
- https://api.dhsprogram.com/html/api-data.cfm
- https://api.dhsprogram.com/html/api-geometry.cfm
- https://api.dhsprogram.com/html/api-advancedqueries.cfm
- https://api.dhsprogram.com/rest/dhs/surveys/CD (métadonnées)
- https://api.dhsprogram.com/rest/dhs/indicators?indicatorIds=… (métadonnées, 28/12/2026)
- https://spatialdata.dhsprogram.com/data
- https://spatialdata.dhsprogram.com/methodology
- https://spatialdata.dhsprogram.com/boundaries
- https://www.statcompiler.com/ (statut HTTP seulement)
- https://microdata.worldbank.org/catalog/7852/study-description
- https://microdata.worldbank.org/catalog/4151/study-description
- https://microdata.worldbank.org/catalog/1313/study-description
- https://microdata.worldbank.org/catalog/2173/study-description
- https://microdata.worldbank.org/index.php/catalog?country[]=COD
- https://microdata.worldbank.org/index.php/terms-of-use
- https://datacatalog.ihsn.org/catalog/9258/study-description
- https://www.uantwerpen.be/en/projects/centre-des-grands-lacs-afrique/donn-es-d-enqu-tes-n/enquete-123-2005-2012/
- https://www.undp.org/sites/g/files/zskgke326/files/2026-02/undp-cd-rapport_final_ecvm_rdc_2024_1.pdf (PDF ECVM 2024)
- https://acp.cd/economie/le-rapport-de-lenquete-sur-les-conditions-de-vie-des-menages-publie-officiellement-ministre-du-plan/
- https://actualite.cd/2026/09/28/rdc-la-cartographie-censitaire-du-rgph-2-officiellement-lancee-kinshasa-avant-le (titre seulement)

**BCC et ministères**

- https://www.bcc.cd/statistiques
- https://www.bcc.cd/statistiques/secteur-reel/inflation
- https://www.bcc.cd/mentions-legales
- https://www.bcc.cd/publications
- https://www.bcc.cd/publications/rapport-annuel
- https://www.bcc.cd/publications/bulletin-de-statistiques
- https://snisrdc.com (page de connexion)
- https://sante.gouv.cd
- https://plan.gouv.cd/
- https://plan.gouv.cd/statistiques/
- https://plan.gouv.cd/projet_programmes/recensement-general-de-la-population-et-de-lhabitat/
- https://budget.gouv.cd/
- https://budget.gouv.cd/exercice-2025/
- https://mines.gouv.cd/
- https://cami.cd

**ITIE / EITI et CENI**

- https://www.itierdc.net/rapports/
- https://www.itierdc.net/donnees/
- https://eiti.org/countries/democratic-republic-congo
- https://eiti.org/documents/eiti-open-data-policy
- https://eiti.org/news/eiti-launches-new-global-database-extractive-sector-data
- https://eiti-database.eiti.org/
- https://www.ceni.cd
- https://bosolo.ceni.cd/
- https://bosolo.ceni.cd/e20231220/bosolo/

**Banque mondiale**

- https://datahelpdesk.worldbank.org/knowledgebase/articles/889392-about-the-indicators-api-documentation
- https://datahelpdesk.worldbank.org/knowledgebase/articles/898581
- https://www.worldbank.org/ext/en/legal/terms-conditions/datasets
- https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets (redirige vers les CGU générales)
- https://data360.worldbank.org/en/int/about
- https://worldbank.github.io/data360-mcp
- https://datacatalog.worldbank.org/search/dataset/0040218/subnational-population-database
- https://blogs.worldbank.org/en/opendata/mapping-poverty-at-the-subnational-level--insights-from-the-worl0

**FMI et FAO**

- https://data.imf.org/en/Resource-Pages/IMF-API
- https://www.imf.org/en/about/copyright-and-terms/index.md
- https://www.imf.org/en/news/articles/2026/06/30/pr26233-drc-imf-executive-board-concludes-2026-aiv-consult-completes-3rd-rev-ecf-arr-2nd-rev-rsf-arr
- https://www.fao.org/contact-us/terms/db-terms-of-use/en/
- https://www.fao.org/statistics/highlights-archive/highlights-detail/faostat-launches-a-new-api-developer-portal-to-make-data-access-easier/en

**OMS et ONU (DESA, UNSD, HCR, OIM)**

- https://www.who.int/data/gho/info/gho-odata-api
- https://www.who.int/data/gho/legacy
- https://www.who.int/about/policies/publishing/data-policy/terms-and-conditions
- https://data.who.int/redirect-pages/footer/learn-more/terms-and-conditions
- https://extranet.who.int/xmart4/docs/xmart_api/use_API.html
- https://ghoapi.azureedge.net/api/DIMENSION (métadonnées)
- https://population.un.org/dataportal/about/dataapi
- https://unstats.un.org/sdgapi/swagger/v1/swagger.json
- https://api.unhcr.org/docs/refugee-statistics.html
- https://data.unhcr.org/en/api/api-registration
- https://dtmapi.readthedocs.io/en/latest/

**HDX, OCHA, PAM**

- https://hdx-hapi.readthedocs.io/en/latest/
- https://docs.humdata.org/about/data-licenses
- https://docs.humdata.org/about/hdx-terms-of-service/hapi-terms-of-service
- https://docs.humdata.org/build/hdx-apis/hapi/available-data
- https://data.humdata.org/api/3/action/package_search (métadonnées cod-ab-cod, cod-ps-cod)
- https://apidoc.reliefweb.int/
- https://api.hpc.tools/docs/v1/
- https://github.com/WFP-VAM/DataBridgesAPI

**Autres organisations internationales et sources de référence**

- https://databrowser.uis.unesco.org/resources
- https://databrowser.uis.unesco.org/terms-and-conditions
- https://www.ilo.org/rights-and-permissions
- https://malariaatlas.org/open-access-policy/
- https://unctadstat.unctad.org/EN/About.html
- https://comtradedeveloper.un.org/
- https://comtradewiki.azurewebsites.net/?p=78
- https://docs.owid.io/projects/etl/api/

**Population maillée et GRID3**

- https://www.worldpop.org/methods/populations/
- https://hub.worldpop.org/project/categories?id=3
- https://hub.worldpop.org/geodata/listing?id=135
- https://wopr.worldpop.org/?COD/Population
- https://www.worldpop.org/sdi/introapi/
- https://data.worldpop.org/repo/prj/Global_2015_2030/R2025A/doc/Global2_Release_Statement_R2025A_v1.pdf
- https://grid3.org
- https://grid3.org/geospatial-data-drc

**Limites administratives et OpenStreetMap**

- https://www.geoboundaries.org/countryDownloads.html
- https://www.geoboundaries.org/api.html
- https://www.geoboundaries.org/api/current/gbOpen/COD/ADM1/ (métadonnées)
- https://gadm.org/license.html
- https://www.naturalearthdata.com/about/terms-of-use/
- https://www.openstreetmap.org/copyright
- https://osmfoundation.org/wiki/Licence/Licence_and_Legal_FAQ
- https://osmfoundation.org/wiki/Licence/Community_Guidelines/Substantial_-_Guideline
- https://osmfoundation.org/wiki/Licence/Attribution_Guidelines
- https://download.geofabrik.de/africa/congo-democratic-republic.html
- https://healthsites.io/

**Forêts et climat**

- https://storage.googleapis.com/earthenginepartners-hansen/GFC-2024-v1.12/download.html
- https://glad.umd.edu/dataset/global-2010-tree-cover-30-m
- https://globalnaturewatch.org/terms/
- https://www.chc.ucsb.edu/data/chirps
- https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels?tab=overview
- https://cds.climate.copernicus.eu/how-to-api
- https://cds.climate.copernicus.eu/licences/cc-by
- https://forum.ecmwf.int/t/cc-by-licence-to-replace-licence-to-use-copernicus-products-on-02-july-2025/13464
- https://www.climatologylab.org/terraclimate.html
- https://developers.google.com/earth-engine/datasets/catalog/IDAHO_EPSCOR_TERRACLIMATE
- https://power.larc.nasa.gov/docs/services/api/
- https://power.larc.nasa.gov/docs/referencing/
- https://www.worldclim.org/data/index.html
- https://www.worldclim.org/data/worldclim21.html

**Conflits**

- https://acleddata.com/terms-of-use/
- https://acleddata.com/eula
- https://acleddata.com/contentusage
- https://acleddata.com/attributionpolicy
- https://acleddata.com/myacled-faqs
- https://acleddata.com/update-log/data-update-integration-data-kivu-security-tracker-acleds-democratic-republic-congo
- https://ucdp.uu.se/downloads/
- https://ucdp.uu.se/apidocs/
- https://kivusecurity.org/ (page vide)

**Mines, énergie et infrastructures**

- https://ipisresearch.be/home/maps-data/open-data/
- https://ipisresearch.be/mapping/webmapping/drcongo/ (redirection seulement)
- https://www.usgs.gov/centers/national-minerals-information-center/congo-kinshasa
- https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits
- https://eogdata.mines.edu/products/vnl/
- https://eogdata.mines.edu/files/EOG_products_CC_License.pdf
- https://www.globio.info/download-grip-dataset
- https://www.hydrosheds.org/terms-of-use
- https://www.hydrosheds.org/products/hydrorivers
- https://ourairports.com/data/

**Histoire, ethnographie et langues**

- https://legacy.slavevoyages.org/blog/legal
- https://legacy.slavevoyages.org/blog/faqs
- https://legacy.slavevoyages.org/blog/downloads-trans-atlantic
- https://legacy.slavevoyages.org/blog/downloads-african-origins
- https://legacy.slavevoyages.org/blog/updated-website
- https://github.com/rice-crc/voyages-api
- https://github.com/D-PLACE/dplace-cldf
- https://github.com/D-PLACE/dplace-dataset-ea
- https://glottolog.org/glottolog/glottologinformation
- https://glottolog.org/meta/downloads
- https://wals.info/
- https://github.com/phlorest/grollemund_et_al2015
- https://diplomatie.belgium.be/fr/archives/sections-et-collections/archives-africaines
- https://www.arch.be/news/files/AfricArch_Fonds_transf%C3%A9r%C3%A9s_2022-12.pdf
- https://www.africamuseum.be/en/legal/data_policy
- https://www.africamuseum.be/en/research/discover/news/archives
- https://kaowarsom.be/en/digital-library/atlas-du-congo-maps
- https://www.kbr.be/en/reproduction-and-copyright-regulations/
- https://www.joshuaproject.net/help/terms
- https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023
- https://international.ipums.org/international-action/sample_details
- https://onlinebooks.library.upenn.edu/webbin/who/Belgian%20Congo
- https://ireda.ceped.org/inventaire/ressources/cod-1984-rec-t1_totaux_definitifs.pdf

### Inaccessibles ou sans contenu lisible (statut : inaccessible)

**Erreur 403**
- ins-rdc.org, ins.cd (Cloudflare) ; mics.unicef.org ; pages node de undp.org ; drcongo.opendataforafrica.org
- data.humdata.org (pages web : dataset, ACLED, FAQ des licences) ; ipcinfo.org
- dtm.iom.int ; unhcr.org (conditions d'utilisation) ; un.org/development/desa/pd
- data.unicef.org (SDMX, FAQ) ; ilostat.ilo.org ; healthdata.org ; trackingsdg7.esmap.org
- ethnologue.com ; hathitrust.org (conditions) ; gallica.bnf.fr (conditions) ; openicpsr.org ; nber.org ; ghdx.healthdata.org
- africamuseum.be (page Stanley)

**Contenu rendu en JavaScript ou vide**
- eiti.org/api ; data.grid3.org ; data-api.globalforestwatch.org ; globalnaturewatch.org/dashboards/country/COD
- export.hotosm.org ; drclicences.cami.cd ; data360.worldbank.org/en/api ; faostat ; data-in-emergencies.fao.org
- population.un.org/wpp ; fts.unocha.org ; api.uis.unesco.org (doc) ; data.malariaatlas.org
- nouveau site slavevoyages.org ; logcluster.org/en/ops/cod ; datasets.wri.org

**Erreur 404, 500 ou absence de réponse**
- portals.landfolio.com/drc (500/404) ; portals.flexicadastre.com
- carto.ceni.cd, cartographie.ceni.cd
- spatialdata.dhsprogram.com/faq ; docs.hotosm.org/raw-data-api ; grid3.org/resources/data-licensing
- emergency.copernicus.eu (citation) ; kivusecurity.org/about/methodology
- extauth.imf.org (ancien portail) ; unstats.un.org/sdgs/unsdg/api

**Indisponibles pour d'autres raisons**
- forobs.jrc.ec.europa.eu/TMF : indisponibilité temporaire
- d-place.org : erreur 504
- academiccommons.columbia.edu : anti-robot
- nathannunn.arts.ubc.ca : vérification JavaScript
- catalog.data.uu.nl : nom de domaine non résolu
- clio-infra.eu : page de fermeture
- lachambre.be (PDF > 10 Mo) et annuaire sanitaire OMS (> 10 Mo) : non lus

**Signalée, à ne pas référencer**
- https://www.rgph-rdc.org/ : domaine détourné vers un site de casino

### Vues seulement en extrait de recherche [R] ou [S] (non lues)

Ces faits sont marqués [R] ou [S] dans le texte :
- UNFPA (population 2025) ;
- annuaire statistique 2020 (PNUD) ;
- licence de GRID3 (Columbia) ;
- JRC TMF ;
- WPP (licence, jeton) ;
- HCR (licence) ;
- IHME (accord) ;
- UN Comtrade (rediffusion) ;
- base API du FMI et retrait de l'ancien portail ;
- FAOSTAT (jeton, bulk) ;
- WUENIC ;
- Doing Business ;
- HYDE 3.4 ;
- Cagé & Rueda ;
- CIA Factbook (arrêt) ;
- ALAC ;
- archives de la Chambre ;
- Annuaire statistique du Congo belge (LoC, CRL) ;
- ONIP.
