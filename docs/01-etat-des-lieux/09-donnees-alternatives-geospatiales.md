# 09 — Données alternatives, géospatiales, environnementales et quasi temps réel

> Mission 09 de l'état des lieux de rdcdata.org. Rédigé le 2026-12-28.
> Périmètre : sources **non traditionnelles** (télédétection, modèles géospatiaux, données de plateformes,
> surveillance épidémiologique) et **méthodes** pour en tirer des indicateurs provinciaux fiables.
> Les sources statistiques classiques sont traitées dans `03-sources-de-donnees.md` ; le découpage territorial
> et H3 dans `04-geographie-territoire.md` ; le modèle de données dans `01-modeles-statistiques.md` ;
> les drapeaux SDMX et la provenance dans `06-gouvernance-juridique-ux.md`.
>
> Convention de fiabilité (identique à la mission 04) :
> **[CONFIRMÉ]** = lu dans la source officielle ou primaire (page du producteur, note de version, métadonnées HDX) ;
> **[SECONDAIRE]** = lu dans une source secondaire ou seulement en extrait de moteur de recherche ;
> **[DÉDUIT]** = raisonnement ou calcul de l'auteur, non vérifié ; **[NON VÉRIFIÉ]** = page inaccessible ou fait non contrôlé.

---

## 1. Résumé

1. **Population sans recensement : la meilleure source est sortie il y a cinq jours.** WorldPop/GRID3 a publié le 23/12/2026 la version **v5.0** de ses estimations « ascendantes » (*bottom-up*) pour **toute la RDC (année 2026)**. Elle couvre les îlots de peuplement, une grille de 100 m, 37 groupes d'âge et de sexe, ainsi que des totaux par **province et zone de santé**. Elle est sous **CC BY 4.0** et fournit une incertitude relative par îlot. Elle est toutefois **recalée sur le total national du WPP 2026 de l'ONU** et entraînée sur des données de campagnes de moustiquaires pour **21 provinces sur 26** [CONFIRMÉ].
2. **Les autres grilles servent de contrôle croisé, pas de référence** : WorldPop Global2 R2025A (2015-2030), GHS-POP (1975-2030) et Meta HRSL (2020, **plus mis à jour depuis 2024**). Selon les études, les écarts entre ces grilles dépassent 60 % pour certains indicateurs d'accès en RDC [CONFIRMÉ].
3. **Les pièges de licence sont nombreux.** Meta RWI est **CC BY-NC 4.0**. Les GRID3 Settlement Extents sont **CC BY-SA 4.0** (partage à l'identique). Les termes **WDPA, EM-DAT, GRDC, GADM et UN Comtrade** interdisent la redistribution. Côté épidémiologie, **ProMED est payant** et le **SNIS/DHIS2 est fermé** [CONFIRMÉ].
4. **Des alternatives ouvertes existent** : BACI (Etalab 2.0) au lieu de Comtrade, la carte USGS des sites miniers 2024-2025 (**CC0**), IPIS (ODC-By), Hansen GFC **v1.13 (2000-2025, CC BY 4.0)**, CHIRPS **v3** (CC BY 4.0) et ERA5 (CC-BY).
5. **Les indices de mobilité (Google, Apple, Meta Movement Range) sont arrêtés depuis 2022.** Ils ne servent plus que d'archives.
6. **Méthode standard proposée** : COG dans R2, puis `exactextract` (fraction de couverture des pixels, opérations pondérées par la population) appliqué aux géométries versionnées, puis Parquet partitionné dans R2, puis sélection dans D1. Chaque étape porte les métadonnées STAC et la provenance, et un contrôle automatique de cohérence.
7. **Règle d'étiquetage** : on étend le champ `nature` (mission 06) avec `modelise`, `mesure_teledetection`, `mesure_terrain`, `indice_proxy`, `surveillance`, `enquete_directe` et `administratif`. On ajoute `type_incertitude`, `borne_inf`/`borne_sup` et `methode_id`. Un indicateur modélisé n'est **jamais** présenté comme une statistique officielle et n'est **jamais** fusionné avec elle dans une même série.

---

## 2. Constats détaillés

### 2.1 Population et peuplement sans recensement

#### 2.1.1 WorldPop « descendant » (top-down) — Global2 R2025A

- Catalogue officiel : séries **2015-2030**, chaque année, **100 m** (pays) ou **1 km** (pays et mosaïque mondiale), release **R2025A v1**. Les jeux « Global1 2000-2020 » sont archivés. Phrase de licence sur la page : « WorldPop datasets are licensed under the Creative Commons Attribution 4.0 International License » — [hub.worldpop.org/project/categories?id=3](https://hub.worldpop.org/project/categories?id=3) [CONFIRMÉ].
- Méthode : les effectifs de recensement et de projection par unité administrative (base mondiale 2015-2030) sont désagrégés sur les cellules « habitées ». Les totaux administratifs officiels sont préservés, avec un ajustement possible aux estimations nationales de l'ONU. La page reconnaît que ces estimations sont « highly uncertain where censuses are very old », ce qui est exactement le cas de la RDC (1984) — [worldpop.org/methods/populations](https://www.worldpop.org/methods/populations/) [CONFIRMÉ].
- La version R2025A est « contrainte » (seules les cellules bâties reçoivent de la population) et la désagrégation se fait par *random forest*. DOI 10.5258/SOTON/WP00839. Financement Gates INV-045237 — [catalogue Earth Engine](https://developers.google.com/earth-engine/datasets/catalog/WorldPop_GP_100m_R2025A_v1_pop) [SECONDAIRE : extrait]. La note de version [Global2_Release_Statement_R2025A_v1.pdf](https://data.worldpop.org/repo/prj/Global_2015_2030/R2025A/doc/Global2_Release_Statement_R2025A_v1.pdf) n'a pas été lue. **On ignore quels totaux provinciaux ont servi d'entrée pour la RDC** [NON VÉRIFIÉ]. C'est pourtant décisif, puisque les sorties top-down reproduisent ces totaux.
- **Usage rdcdata [DÉDUIT]** : séries annuelles 2015-2030 comparables entre pays et servant de pondération pour l'harmonisation territoriale (déjà retenue par la mission 04, §R7). Elles ne fournissent **pas** une estimation indépendante des effectifs provinciaux.

#### 2.1.2 WorldPop / GRID3 « ascendant » (bottom-up, WOPR) pour la RDC — v1.0 → **v5.0**

Historique des versions, d'après le répertoire [data.worldpop.org/repo/wopr/COD/population/](https://data.worldpop.org/repo/wopr/COD/population/) et la note de version v5.0 [CONFIRMÉ] :

| Version | Date | Couverture | Données de réponse |
|---|---|---|---|
| v1.0 | 20/05/2019 | Kinshasa, Kongo-Central, Kwango, Kwilu, Mai-Ndombe (DOI 10.5258/SOTON/WP00658) | micro-recensement |
| v2.0 | 27/05/2020 | idem ; zone habitée tirée des empreintes de bâtiments | micro-recensement |
| v3.0 | 04/01/2022 | Haut-Katanga, Haut-Lomami, Ituri, Kasaï, Kasaï-Oriental, Lomami, Sud-Kivu | micro-recensement GRID3 de 2021 (1 497 grappes sur 1 596) |
| v4.1 → v4.4 | 08/2024 → 22/12/2025 | 4 → 11 → 17 → **26 provinces** (mosaïque) | enquêtes PDRS du PNLP (campagnes de moustiquaires) |
| **v5.0** | **23/12/2026** | **toute la RDC, modèle unique, année de référence 2026** | PNLP 2019-2026 (21 provinces) |

Le micro-recensement de 2021 a été mené par Flowminder, WorldPop et l'École de santé publique de Kinshasa, sous l'autorisation et la supervision de l'INS (Bureau central du recensement). Le BCR archive les données nettoyées — [grid3.org/news/popestimates-drc-survey](https://grid3.org/news/popestimates-drc-survey) [CONFIRMÉ].

**Note de version v5.0** — [COD_population_v5_0_README.pdf](https://data.worldpop.org/repo/wopr/COD/population/v5.0/COD_population_v5_0_README.pdf) (texte extrait et lu intégralement jusqu'au tableau 1) [CONFIRMÉ] :
- **Unités de modélisation** : les îlots de peuplement GRID3 (*settlement blocks*, extents v4.0 représentant 2026). Variable modélisée : personnes par bâtiment, multipliée par le nombre de bâtiments. Cadre **bayésien hiérarchique**.
- **Recalage** : « The model-based estimates finally were scaled to the UN WPP 2026 median value ». Le **total national n'est donc pas une estimation indépendante** : c'est la répartition infranationale qui fait la valeur du produit.
- **Contenu de la livraison** : `blocks.gpkg` (779 Mo), `blocks_agesex.gpkg` (1,2 Go), `gridded.tif` (100 m, **47 Mo**), `agesex.zip` (37 rasters, 1,4 Go) et **`admin.zip` (16 Ko)**. Ce dernier contient deux CSV de totaux par **province** et par **zone de santé**, avec la population et la fraction de moins de 5 ans.
- **Incertitude** : par îlot, `pop_model_uncertainty = (borne sup. – borne inf. de l'intervalle de crédibilité à 95 %) / moyenne`. Un drapeau `imputed_flag` signale les îlots imputés. La v2.0 avait supprimé les tuiles d'incertitude. **Aucun échantillon a posteriori n'est livré.**
- **Limites déclarées** :
  - le nombre de personnes par ménage collecté lors des campagnes de moustiquaires est **incité à la hausse**, car le nombre de moustiquaires reçues est proportionnel à la taille du ménage ; ce biais est filtré, mais un biais systématique reste probable ;
  - les données couvrent **21 provinces sur 26**, avec une incertitude plus forte ailleurs. D'après le tableau 1, il manque **Kasaï, Kasaï-Central, Kasaï-Oriental, Lualaba et Nord-Ubangi** [DÉDUIT de la liste] ;
  - les déplacements, conflits et catastrophes ne sont **pas** pris en compte ;
  - les valeurs sont fractionnaires : il faut agréger avant d'afficher ;
  - la *mastergrid* v4.x/v5.0 **n'est pas alignée** sur les v1-v3.
- **Licence** : « These data may be redistributed following the terms of a Creative Commons Attribution 4.0 International (CC BY 4.0) license ». Mention : « operational population estimates and are not official government statistics ». DOI 10.5258/SOTON/WP00894.
- La note v4.3 (29/08/2025, 17 provinces, découpée sur les aires de santé GRID3 v6.0) porte la même licence CC BY 4.0 — [COD_population_v4.3_README.pdf](https://data.worldpop.org/repo/wopr/COD/population/v4.3/COD_population_v4.3_README.pdf) [CONFIRMÉ].

**Pour rdcdata [DÉDUIT]** : WOPR v5.0 est la meilleure source disponible pour un **indicateur de population provinciale et par zone de santé, nature `modelise`**, avec un intervalle. Il faut le publier **à côté** des projections officielles (INS et COD-PS, dont la projection humanitaire 2024 sur HDX), jamais à leur place.

#### 2.1.3 GRID3 (couches de base)

- La COD-AB 2026 dérive des aires de santé GRID3 (voir mission 04).
- **Settlement Extents** : **CC BY-SA 4.0** d'après les notes de version v3.1 et l'annonce v4.0 de CIESIN, en GeoPackage — [ciesin.columbia.edu/news/new-settlement-block-data-released-democratic-republic-congo](https://ciesin.columbia.edu/news/new-settlement-block-data-released-democratic-republic-congo) ; notes sur [academiccommons.columbia.edu](https://academiccommons.columbia.edu/doi/10.7916/pm7h-dc90/download) [SECONDAIRE : extraits]. **Le partage à l'identique (SA) impose la même licence aux œuvres dérivées** : on ne peut pas mêler ces géométries à des couches sous une autre licence et republier le tout sous CC BY.
- **Settlement Names v6.0** : CC BY 4.0 [SECONDAIRE].
- **Health Facilities v7.0** (10/2025) : licence non visible dans l'extrait. Les versions anciennes étaient décrites comme « not fully validated by government officials » [SECONDAIRE]. La mission 03 signale une v10.0 en décembre 2026.
- Le site data.grid3.org est rendu en JavaScript et le dépôt Columbia est protégé par un anti-robot (mission 04) : **chaque licence doit être relue version par version** au moment de l'ingestion.

#### 2.1.4 Meta Data for Good (métadonnées HDX lues par une requête unique `package_search`)

| Jeu | Licence HDX | Couverture / fraîcheur | Remarque |
|---|---|---|---|
| High Resolution Population Density Maps (HRSL) RDC | **CC BY** | 2020 ; 7 couches (total, femmes, hommes, < 5 ans, 15-24 ans, 60 ans et plus, femmes 15-49 ans) ; CSV et GeoTIFF d'environ 100 Mo par couche | « as of 2024, Meta's high resolution population density maps are no longer being updated » [CONFIRMÉ] |
| **Relative Wealth Index** | **CC BY-NC 4.0** (champ `license_other`) | 93 pays, mailles de 2,4 km, vintage avril 2021 | **Usage non commercial uniquement**. Citation obligatoire : Chi, Fang, Chatterjee, Blumenstock, *PNAS* 2022, 119(3), DOI 10.1073/pnas.2113658119 [CONFIRMÉ] |
| Social Connectedness Index | **CC0** | instantané 12/2025-01/2026 ; découpages GADM1 et geoBoundaries ADM1 | « we do not recommend it being interpreted as a time series » [CONFIRMÉ] |
| Commuting Zones | CC BY | 03/2023 | zones sensibles retirées [CONFIRMÉ] |
| Movement Range Maps | CC BY | **arrêté le 24/05/2022** | archive COVID [CONFIRMÉ] |

Méthode du RWI : enquêtes de ménages (DHS) + imagerie satellitaire + données de réseau mobile et de connectivité Facebook, puis apprentissage profond. L'indice est validé contre les DHS — [ai.meta.com/ai-for-good/datasets/relative-wealth-index](https://ai.meta.com/ai-for-good/datasets/relative-wealth-index/) [CONFIRMÉ]. La page n'indique ni R² ni licence.

#### 2.1.5 Empreintes de bâtiments

- **Google Open Buildings v3** (imagerie de mai 2023) : environ 1,8 milliard de bâtiments, la RDC est dans la liste. Les polygones ont un score de confiance ≥ 0,65, avec des seuils par tuile correspondant à une précision de 80, 85 ou 90 %. Les zones sensibles et de conflit peuvent être omises. Licence **au choix : CC BY 4.0 ou ODbL v1.0** — [sites.research.google/gr/open-buildings](https://sites.research.google/gr/open-buildings/) [CONFIRMÉ]. Un « Temporal Dataset » 2.5D est annoncé mais n'est pas décrit sur la page [NON VÉRIFIÉ].
- **Microsoft Global ML Building Footprints** : licence **CDLA Permissive 2.0** (et non plus ODbL). Imagerie Bing de 2014 à 2024, complétée par Vexcel 2025-2026. GeoJSON ligne par ligne, partitionné par pays et quadkey. Précision Afrique **94,4 %**, rappel **70,9 %**. Hauteurs estimées et `null` si non mesurées depuis la mise à jour du 12/11/2026 — [github.com/microsoft/GlobalMLBuildingFootprints](https://github.com/microsoft/GlobalMLBuildingFootprints) [CONFIRMÉ]. Le README se contredit sur le volume (1,4 milliard contre 999 millions).
- **Usage rdcdata [DÉDUIT]** : nombre et surface bâtie par province, zone de santé et cellule H3, comme indicateur de télédétection et pour l'urbanisation. Un rappel de 70,9 % signifie qu'environ 3 bâtiments sur 10 manquent : publier un « nombre de bâtiments détectés », **pas** un « nombre de bâtiments ».

#### 2.1.6 GHSL (Commission européenne, JRC)

- **GHS-POP R2023A** : 1975-2030 par pas de 5 ans, 100 m et 1 km (Mollweide EPSG:54009, plus des versions WGS84). Il est **dérivé de GPWv4.11** ; 2025 et 2030 sont des projections. DOI 10.2905/2FF68A52-5B5B-4A22-8F40-C41DA8332CFE — [catalogue Earth Engine](https://developers.google.com/earth-engine/datasets/catalog/JRC_GHSL_P2023A_GHS_POP) [SECONDAIRE : extrait].
- Licence CC BY 4.0 selon le registre AWS — [registry.opendata.aws/ghs-pop](https://registry.opendata.aws/ghs-pop/) [SECONDAIRE].
- **Le site GHSL et le catalogue JRC redirigeaient le 28/12/2026 vers une page « temporary unavailability »** : [human-settlement.emergency.copernicus.eu/download.php](https://human-settlement.emergency.copernicus.eu/download.php) [inaccessible]. Une release plus récente que R2023A n'a pas pu être vérifiée.
- **Intérêt [DÉDUIT]** : la profondeur historique (1975), pertinente pour le volet histoire et urbanisation. Comme pour WorldPop top-down, la répartition dépend des entrées de recensement, ici GPW, donc du recensement de 1984 projeté.

#### 2.1.7 Fiabilité comparée en RDC (littérature)

- **Hierink *et al.*, *Communications Medicine* 2022** (prépublication Research Square lue, CC BY 4.0) — [doi.org/10.1038/s43856-022-00179-4](https://doi.org/10.1038/s43856-022-00179-4) [CONFIRMÉ, texte de la prépublication] :
  - L'étude compare six grilles : WorldPop top-down contraint et non contraint, HRSL, GPWv4, LandScan et GHS-POP.
  - Les écarts de couverture d'accès aux soins à 1 h dépassent 70 % au niveau infranational.
  - En RDC, les tendances divergent fortement : GPWv4 et WorldPop non contraint sont plus bas.
  - Sur les 7 provinces de WOPR v3, la couverture relative *bottom-up* reste dans la fourchette des jeux top-down contraints, mais les **effectifs absolus sont nettement plus faibles** dans le *bottom-up*.
  - Les auteurs concluent qu'il est « impossible to indicate the best gridded population dataset ».
- **Biais rural** : selon *Nature Communications* 2025, toutes les grilles mondiales sous-estiment la population rurale, d'environ –53 % (WorldPop) à –84 % (GHS-POP) — [nature.com/articles/s41467-025-56906-7](https://www.nature.com/articles/s41467-025-56906-7) (HTTP 503 à la lecture) [SECONDAIRE : extrait ; non spécifique à la RDC].
- **Conséquence [DÉDUIT]** : rdcdata doit afficher **plusieurs estimations côte à côte** (page « comparateur de sources de population ») et utiliser l'écart entre sources comme mesure d'incertitude, en plus des intervalles propres à chaque modèle.

### 2.2 Économie par télédétection et données non traditionnelles

#### 2.2.1 Lumières nocturnes (VIIRS)

- **NASA Black Marble** :
  - VNP46A2 est quotidien, corrigé de la lune et comblé ; VNP46A3 est mensuel ; tous deux à **15 secondes d'arc (environ 500 m)**.
  - La **Collection 2** est en vigueur depuis le 25/08/2025 (Collection 1 arrêtée) ; VNP46A3 v2 démarre le 01/01/2012, DOI 10.5067/VIIRS/VNP46A3.002.
  - Les fiches data.gov indiquent la licence « U.S. Government Works » (domaine public).
  - Un bandeau signalait que le site n'était pas mis à jour en raison d'une interruption du financement fédéral.
  - Sources : [earthdata VNP46A2](https://www.earthdata.nasa.gov/data/catalog/laads-vnp46a2-2), [catalog.data.gov VNP46A3](https://catalog.data.gov/dataset/viirs-npp-lunar-brdf-adjusted-nighttime-lights-monthly-l3-global-15-arc-second-linear-lat-) [SECONDAIRE : extraits ; earthdata.nasa.gov a répondu 403 à la lecture directe].
- **EOG (Colorado School of Mines) VNL** :
  - Annuel V2/V2.1/**V2.2** : moyenne, médiane, versions masquées, etc. ; mensuel (vcm / vcmsl) ; GeoTIFF EPSG:4326 à 15 secondes d'arc.
  - Licence : « Many of the VIIRS Nighttime Lights data are available under Creative Commons Attribution 4.0 » — « many », pas toutes. Citation EOG exigée.
  - **Mise en garde** : un zéro dans les zones sans couverture sans nuages ne signifie pas une absence de lumière.
  - Source : [eogdata.mines.edu/products/vnl](https://eogdata.mines.edu/products/vnl/) [CONFIRMÉ].
- **Usage rdcdata [DÉDUIT]** :
  - publier la radiance par province, territoire et zone de santé ainsi que la part de la population vivant dans des cellules éclairées, en **`mesure_teledetection`** ;
  - ne la présenter comme « proxy d'activité économique » (`indice_proxy`) qu'avec un avertissement ;
  - en RDC, l'éclairage est faible hors des villes, les torchères existent (côte de Moanda) et la couverture nuageuse en saison des pluies est forte (masques et `cf_cvg` à exploiter).

#### 2.2.2 Activité minière

- **IPIS** :
  - Données de visites de sites artisanaux (est et sud-est de la RDC, depuis 2009) en CSV avec dictionnaire de données, sous **ODC-By v1.0**.
  - Attribution : « Source: IPIS – International Peace Information Service vzw ».
  - Mises à jour plusieurs fois par an. Depuis 2025, un enfant est défini comme une personne de moins de 18 ans (au lieu de 16) : **rupture de série** (drapeau `B`).
  - Source : [ipisresearch.be/home/maps-data/open-data](https://ipisresearch.be/home/maps-data/open-data/) [CONFIRMÉ].
- **USGS** :
  - Sites miniers de 7 provinces de l'est (Bas-Uélé, Haut-Uélé, Ituri, Nord-Kivu, Sud-Kivu, Maniema, Tanganyika), interprétés sur l'imagerie haute résolution 2024-2025, sous **CC0 1.0**, DOI 10.5066/P1BN9M6X (publié le 17/11/2026).
  - Attributs : méthode d'excavation, échelle, substance visée, surface, statut d'activité.
  - Source : [usgs.gov/data/mine-sites-eastern-provinces-...](https://www.usgs.gov/data/mine-sites-eastern-provinces-democratic-republic-congo-interpreted-2024-2025-high-resolution) [CONFIRMÉ].
- **Usage [DÉDUIT]** : nombre de sites et de sites actifs par province, territoire et substance, avec l'**année d'observation** (pas de série annuelle continue). Les attributs IPIS liés aux groupes armés relèvent d'un **thème sensible** : à publier seulement en agrégé, avec une note éditoriale.

#### 2.2.3 Prix sur les marchés (PAM / WFP VAM)

- Sur HDX, `wfp-food-prices-for-democratic-republic-of-the-congo` :
  - licence **CC BY-IGO** ; période 15/01/2007 → 15/09/2026 ; mise à jour mensuelle annoncée (« may occur more or less frequently ») ;
  - CSV des prix (12,4 Mo) et CSV des marchés (22 Ko).
  - Source : métadonnées HDX `package_search` [CONFIRMÉ]. Les pages HDX renvoient 403 à la lecture directe.
- **Usage [DÉDUIT]** : médiane par province et par produit (maïs, manioc, riz…), avec le nombre de marchés observés comme indicateur de couverture. Les **marchés ne sont pas un échantillon représentatif** de la province : nature `enquete_directe` non pondérée, avec un avertissement.

#### 2.2.4 Commerce : statistiques miroirs

- **UN Comtrade** :
  - Clé gratuite limitée à 500 appels par jour. La redistribution « as is » exige un abonnement **Premium Pro**. Une page d'aide laisse plus de latitude pour les données « transformées », ce qui est contradictoire.
  - Sources : [comtrade.un.org/licenseagreement.html](https://comtrade.un.org/licenseagreement.html), [comtradewiki (données transformées)](https://comtradewiki.azurewebsites.net/?p=893) [SECONDAIRE : extraits].
- **BACI (CEPII)** :
  - Flux bilatéraux réconciliés à partir de Comtrade (importations CAF converties en FAB, pondération par la fiabilité des déclarants), environ 200 pays, SH à 6 chiffres.
  - Version **202601** (30/01/2026), HS92 1995-2024 … HS22 2022-2024. **Licence Etalab 2.0**, téléchargement direct.
  - Source : [cepii.fr BACI](https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37) [CONFIRMÉ].
- **Usage [DÉDUIT]** : BACI fournit les exportations « miroir » de la RDC (cobalt, cuivre, or, coltan) déclarées par les partenaires. C'est utile parce que les déclarations nationales sont lacunaires. Ces données restent **nationales** : aucune ventilation provinciale.

#### 2.2.5 Téléphonie mobile

- **ARPTC** (régulateur) : observatoire trimestriel, avec environ 77 millions d'abonnements mobiles actifs, 39 millions d'abonnements à l'internet mobile et 665,6 M USD de chiffre d'affaires au T2 2026. Kinshasa concentre plus de 19 millions d'abonnements — [acp.cd](https://acp.cd/economie/rdc-telecoms-77-millions-dabonnements-actifs-recenses-au-2eme-trimestre-2026-arptc/), [acp.cd (Kinshasa)](https://acp.cd/economie/telecoms-kinshasa-concentre-plus-de-19-millions-dabonnements-mobiles-actifs/) [SECONDAIRE : presse ; 77 contre 78,7 millions selon les sources]. Le rapport PDF de l'ARPTC n'a pas été trouvé [NON VÉRIFIÉ]. **C'est une source officielle (administrative) qui relève de la mission 03** ; une ventilation provinciale serait à demander.
- **GSMA Intelligence** : service payant, non lu [NON VÉRIFIÉ].
- **Données détaillées d'appels (CDR)** : elles exigent un accord avec les opérateurs et ne sont jamais publiables en brut [DÉDUIT]. Hors périmètre du MVP.
- **Meta SCI (CC0)** : liens sociaux entre unités administratives. Publiable, mais c'est un instantané non comparable dans le temps [CONFIRMÉ].

#### 2.2.6 Indices de mobilité — obsolètes

- **Google Community Mobility Reports** : arrêtés le **15/10/2022**, archives toujours disponibles — [support.google.com/covid19-mobility](https://support.google.com/covid19-mobility/answer/9824897) [SECONDAIRE : extrait].
- **Apple** : arrêté avant octobre 2022 — [arxiv.org/abs/2210.09714](https://arxiv.org/abs/2210.09714v1) [SECONDAIRE].
- **Meta Movement Range** : arrêté le 24/05/2022 [CONFIRMÉ, HDX].
- **Verdict** : aucune valeur pour des indicateurs actuels. Ces données pourraient seulement documenter la période COVID 2020-2022, en P3.

### 2.3 Environnement et climat

#### 2.3.1 Forêts

- **Hansen / UMD Global Forest Change v1.13** :
  - **Période** : 2000-2025, 1 seconde d'arc (environ 30 m), tuiles de 10°×10°.
  - **Couches** : `treecover2000`, `lossyear`, `gain` (2000-2012), `first`, `last`.
  - **Changements de méthode** : Landsat 8 utilisé dès 2013, Landsat 9 dès 2022, pertes retraitées depuis 2011 ; une v2.0 est annoncée sans date.
  - **Licence** : **CC BY 4.0**, crédit d'affichage obligatoire « Source: Hansen/UMD/Google/USGS/NASA ».
  - **Mises en garde** :
    - les années antérieures à 2011 n'ont pas été retraitées ;
    - il faut combiner v1.0 et v1.13 avec prudence ;
    - une moyenne mobile sur 3 ans est recommandée pour lire les tendances ;
    - **« definitive area estimation should not be made using pixels counts from the forest loss layers »** (citée d'après la page v1.12) ;
    - la page indique « 1-20 » pour `lossyear` alors qu'elle couvre 2001-2025 : coquille de la source.
  - Sources : [GFC-2025-v1.13](https://storage.googleapis.com/earthenginepartners-hansen/GFC-2025-v1.13/download.html), [GFC-2024-v1.12](https://storage.googleapis.com/earthenginepartners-hansen/GFC-2024-v1.12/download.html) [CONFIRMÉ]. La mission 03 citait encore v1.12.
- **Alertes intégrées GFW** (GLAD-L 30 m tous les 8 jours, GLAD-S2 tous les 5 jours, RADD Sentinel-1 10 m tous les 6 à 12 jours, plus DIST-ALERT) : RADD est validé dans le bassin du Congo (environ 2 % de faux positifs et 5 % de faux négatifs pour les perturbations de plus de 0,2 ha) — [GFW blog](https://www.globalforestwatch.org/blog/data-and-tools/integrated-deforestation-alerts) [SECONDAIRE]. Licence des alertes non lue [NON VÉRIFIÉ].
- **Moteurs de perte forestière WRI / Google DeepMind v1.3 (2001-2025, 1 km)** : ils permettent de distinguer agriculture itinérante, exploitation forestière, etc. — [catalogue Earth Engine](https://developers.google.com/earth-engine/datasets/catalog/projects_landandcarbon_assets_wri_gdm_drivers_forest_loss_1km_v1_3_2001_2025) [SECONDAIRE]. Licence non lue.

#### 2.3.2 Tourbières de la Cuvette centrale

- **Crezee *et al.*, *Nature Geoscience* 15, 639-644 (2022)** : 167 600 km² de tourbières (36 % des tourbières tropicales mondiales), **29,0 PgC** (IC à 95 % : 26,3-32,2) — [nature.com/articles/s41561-022-00966-7](https://www.nature.com/articles/s41561-022-00966-7) [SECONDAIRE : extraits]. Les conditions de réutilisation de la carte (portail St Andrews) n'ont pas été vues [NON VÉRIFIÉ].
- **Usage [DÉDUIT]** : surface de tourbière et stock de carbone par province (Équateur, Tshuapa, Mai-Ndombe, Sud-Ubangi…), en nature `modelise` avec IC. C'est un indicateur « vitrine » rare et propre à la RDC.

#### 2.3.3 Aires protégées — WDPA : licence restrictive

Conditions de Protected Planet — [protectedplanet.net/en/legal](https://www.protectedplanet.net/en/legal) [CONFIRMÉ] :
- **Aucune redistribution**, même partielle : ni téléchargement web, ni service web, ni « interactive maps with download access », ni KML.
- Pas d'usage commercial sans autorisation écrite.
- Les œuvres dérivées ne peuvent être ni sous-licenciées ni **rendues téléchargeables**.
- L'affichage est permis si les données « are not downloadable », avec l'attribution, le mois et l'année de version, un lien vers Protected Planet et deux exemplaires gratuits des publications.

**Conséquence [DÉDUIT]** :
- pas de couche WDPA dans les PMTiles (des tuiles vectorielles sont, de fait, téléchargeables) ;
- un indicateur agrégé du type « % de la superficie provinciale en aire protégée » est **probablement** une œuvre dérivée non téléchargeable, ce qui est incompatible avec une API ouverte et un export CSV ;
- il faut **demander une autorisation écrite à l'UNEP-WCMC**, ou utiliser des limites ICCN ou OSM (ODbL) [NON VÉRIFIÉ].

#### 2.3.4 Biodiversité — GBIF

- Chaque jeu d'occurrences porte **CC0, CC BY ou CC BY-NC** ; plus de 82 % des enregistrements sont sous CC0 ou CC BY.
- Chaque téléchargement reçoit un DOI. Pour des données fortement filtrées, on crée un « derived dataset » avec son propre DOI (compte GBIF requis, liste des datasetKeys).
- Sources : [gbif.org/citation-guidelines](https://gbif.org/citation-guidelines), [data-blog.gbif.org (licences)](https://data-blog.gbif.org/post/gbif-occurrence-license-processing/) [SECONDAIRE : extraits ; gbif.org/terms/licences a répondu 403].
- **Usage [DÉDUIT]** : richesse spécifique observée par province, **en excluant les enregistrements CC BY-NC**. Il faut afficher l'**effort d'échantillonnage** (nombre d'occurrences), car la richesse observée reflète surtout où les naturalistes sont allés.

#### 2.3.5 Climat

- **CHIRPS v3** :
  - 0,05°, terres seulement, 1981 à aujourd'hui ; produit préliminaire publié 2 jours après chaque pentade ; produit final mensuel.
  - Formats GeoTIFF, NetCDF et COG ; sous-domaine Afrique disponible.
  - Licence **CC BY 4.0** ; citer le CHC et Funk *et al.* 2026.
  - « production of CHIRPS v2.0 will continue through 2026 » : la v2 s'arrête **dans 3 jours**.
  - Source : [chc.ucsb.edu/data/chirps3](https://www.chc.ucsb.edu/data/chirps3) [CONFIRMÉ]. **Divergence** : la mission 03 classait CHIRPS en domaine public (CC0), ce qui vaut pour la v2 ; la v3 est sous CC BY 4.0.
- **ERA5** : 0,25° (atmosphère), horaire, **1940 à aujourd'hui**, latence d'environ 5 jours (ERA5T), licence affichée « CC-BY » sans numéro de version — [cds.climate.copernicus.eu ERA5 single levels](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels) [CONFIRMÉ]. Un compte CDS est nécessaire pour l'API [DÉDUIT].
- **CMIP6** : la page WCRP a répondu 403 [inaccessible]. Licence non vérifiée. Pour des projections provinciales, mieux vaut un produit déjà réduit d'échelle (NEX-GDDP-CMIP6, portail climatique de la Banque mondiale) [NON VÉRIFIÉ].

#### 2.3.6 Hydrologie du fleuve Congo

- **GRDC** :
  - données « only for research purposes » ; usage commercial interdit ;
  - **redistribution à des tiers interdite, y compris sur internet** ;
  - les analyses et produits statistiques sont permis avec la citation « The Global Runoff Data Centre, 56068 Koblenz, Germany ».
  - Source : [grdc.bafg.de/data/data_portal](https://grdc.bafg.de/data/data_portal/) [CONFIRMÉ].
  - **Les débits bruts de Kinshasa/Brazzaville ne sont donc pas republiables.**
- **Altimétrie satellitaire DAHITI (TUM)** : séries de niveaux d'eau sur le Congo. Une station (ID 9370) est située vers 13,59°E / 5,64°S, plus près de Matadi que de Kinshasa — [dahiti.dgfi.tum.de/9370](https://dahiti.dgfi.tum.de/9370/) [SECONDAIRE]. Licence non vérifiée. Hydroweb (Theia) : non consulté.
- La station Kinshasa/Brazzaville est l'exutoire de référence du bassin — [HESS 26, 1857, 2022](https://hess.copernicus.org/articles/26/1857/2022/hess-26-1857-2022.html) [SECONDAIRE].
- La **RVF** (Régie des voies fluviales) et la **CICOS** n'ont pas de portail trouvé [NON VÉRIFIÉ]. Une convention de données est à rechercher.

#### 2.3.7 Catastrophes

- **EM-DAT** :
  - données publiques **sur inscription** ; usage non commercial ; **pas de redistribution ni de base dérivée** ;
  - archive sous **CC BY-NC-ND 4.0** ; l'API est réservée aux clients commerciaux ;
  - un « License Agreement 2026 » remplace les anciennes conditions.
  - Sources : [doc.emdat.be/docs/legal/terms-of-use](https://doc.emdat.be/docs/legal/terms-of-use/) (404 à la lecture directe), [FAQ EM-DAT](https://doc.emdat.be/docs/additional-resources-and-tutorials/faq) [SECONDAIRE : extraits].
  - **Verdict** : liens et chiffres cités ponctuellement seulement.
- **GDACS** : page de conditions en 404 [NON VÉRIFIÉ]. Flux RSS et API d'alertes à évaluer.

#### 2.3.8 Qualité de l'air

- **OpenAQ** :
  - clé d'API obligatoire, une seule par personne ;
  - **les licences restent celles de chaque fournisseur** ;
  - attribution à OpenAQ **et** aux sources.
  - Source : [docs.openaq.org/about/terms](https://docs.openaq.org/about/terms) [CONFIRMÉ].
- **Kinshasa** :
  - 4 capteurs PurpleAir déployés vers 2020 ont mesuré des PM2,5 plus de 4 fois supérieures à la valeur guide de l'OMS ;
  - « no publicly available PM2.5 monitoring » avant cette étude ;
  - le moniteur de l'ambassade des États-Unis était « Not Available » en février 2025 ;
  - un projet KINAQ (WASARU / Columbia) existe.
  - Sources : [eos.org](https://eos.org/articles/cheap-sensors-provide-missing-air-quality-data-in-african-cities), [epic.uchicago.edu](https://epic.uchicago.edu/news/democratic-republic-of-the-congo-gains-access-to-air-pollution-data/) [SECONDAIRE].
  - **Verdict** : aucun réseau stable et ouvert vérifié. Pour des valeurs provinciales, utiliser des PM2,5 issues du satellite ou de réanalyses (CAMS, licence non vérifiée), en nature `modelise`.

### 2.4 Santé et épidémies quasi temps réel

- **Licences OMS** :
  - **publications** (sitreps, bulletins, WER) : **CC BY-NC-SA 3.0 IGO**, usage commercial sur autorisation — [who.int/about/policies/publishing/copyright](https://www.who.int/about/policies/publishing/copyright) [CONFIRMÉ] ;
  - **jeux de données data.who.int** : CC BY 4.0 « unless specifically indicated otherwise », avec des conditions additionnelles. D'après les métadonnées GHO, les **modifications des jeux exigent une autorisation écrite de l'OMS** — [data.who.int terms](https://data.who.int/redirect-pages/footer/learn-more/terms-and-conditions), [fiche WHO_GHO (Banque mondiale)](https://data360files.worldbank.org/data360-data/datasetmetadata/WHO_GHO.pdf) [SECONDAIRE : extraits].
  - **Conséquence [DÉDUIT]** : extraire des **chiffres** d'un sitrep pour les republier sous forme de faits (cas, décès, date, zone) reste a priori possible, mais pas de republication des PDF. Rester non commercial et citer chaque bulletin.
- **Disease Outbreak News (DON)** : il existe un point d'accès Sitefinity/OData, `https://www.who.int/api/news/diseaseoutbreaknews`, documenté seulement par la page d'aide auto-générée `/sfhelp` — [who.int/api/news/diseaseoutbreaknews/sfhelp](https://www.who.int/api/news/diseaseoutbreaknews/sfhelp) [SECONDAIRE]. Rien d'officiel : l'API peut changer sans préavis. Ce sont des textes, pas des séries.
- **Mpox** :
  - tableau de bord mondial de l'OMS, avec des données de surveillance mises à jour **mensuellement** (sitreps 2026) ;
  - le sitrep 67 avertit que les données de la RDC sont **retardées** parce que le pays est mobilisé par une épidémie de **virus Bundibugyo** (Ebola).
  - Sources : [sitrep 67](https://cdn.who.int/media/docs/default-source/_sage-2026/multi-country-outbreak-of-mpox--external-situation-report_67.pdf), [Our World in Data](https://ourworldindata.org/grapher/monkeypox) [SECONDAIRE : extraits].
- **Ebola (Bundibugyo, 2026), choléra, rougeole** : couvertes par les rapports de situation de l'OMS AFRO (PDF), le bulletin trimestriel EPR RDC et la presse — [afro.who.int (sitrep semaine 34)](https://afro.who.int/sites/default/files/2026-09/Week%2034%20Situation%20Report_0.pdf), [bulletin trimestriel EPR RDC](https://www.afro.who.int/sites/default/files/2026-04/Bulletin%20trimestriel_%20janvier-mars_2026_Cluster%20EPR%20DRC.pdf) [SECONDAIRE : non lus en entier]. Les chiffres cités par la presse (plus de 3 600 cas confirmés fin juillet 2026, PHECS déclarée par l'Africa CDC le 18/05/2026) **n'ont pas été vérifiés** dans une source primaire.
- **Africa CDC** : aucun rapport hebdomadaire de surveillance basée sur les événements n'a été trouvé [NON VÉRIFIÉ].
- **ProMED** :
  - abonnement depuis juillet 2023 ; flux RSS et Twitter coupés le 02/06/2023 ;
  - formule « freemium » de 5 messages par mois.
  - Sources : [isid.org/futureofpromed](https://isid.org/futureofpromed/), [promedmail.org/freemium-welcome](https://www.promedmail.org/freemium-welcome) [SECONDAIRE].
  - **Verdict** : ce n'est pas une source de données pour rdcdata.
- **DHIS2 / SNIS** :
  - connexion requise, aucun tableau de bord public (mission 03) ;
  - complétude des rapports « routinely » supérieure à 80 % selon dhis2.org — [dhis2.org/?p=8768](https://dhis2.org/?p=8768) [SECONDAIRE].
  - **Une convention avec le ministère est le seul chemin.** Les annuaires sanitaires publiés (PDF) relèvent de la mission 03.
- **Couverture vaccinale modélisée** :
  - estimations à 1 km de DTP1-3 et VAR1, avec les enfants « zéro dose », tirées de l'**ECV 2023** (plus de 79 000 ménages, cadre géostatistique bayésien) ;
  - données publiées par l'Université de Southampton en décembre 2025.
  - Sources : [worldpop.org/?p=16102](https://www.worldpop.org/?p=16102), [eprints.soton.ac.uk/508080](https://eprints.soton.ac.uk/508080) [SECONDAIRE : extraits]. Licence non lue.
- **Ce qui est publiable [DÉDUIT, à valider par la mission juridique]** :
  1. comptes agrégés par province ou zone de santé et par semaine, tirés des sitreps officiels, avec le statut `P` (provisoire) et la nature `surveillance` ;
  2. jamais de listes linéaires ni de cas individuels ;
  3. masquer les très petits effectifs (`Q`) en zone de faible population ;
  4. toujours afficher la date du bulletin source et le délai de notification.

### 2.5 Méthodes

#### 2.5.1 Statistiques zonales

- **exactextract** (C++ avec liaisons Python et R, **Apache-2.0**, paquet PyPI `exactextract`) — [isciences.github.io/exactextract](https://isciences.github.io/exactextract/), [github.com/isciences/exactextract](https://github.com/isciences/exactextract) [CONFIRMÉ] :
  - calcule « the fraction of each pixel that is covered by a polygon » et pondère les calculs par cette fraction, **sans test point-dans-polygone** ;
  - point d'entrée `exact_extract(rast, polys, ops, include_cols=[...])` ; entrées gdal, rasterio, geopandas et **xarray** ; sorties GeoJSON, **pandas** ou GDAL.
- **Opérations** — [isciences.github.io/exactextract/operations.html](https://isciences.github.io/exactextract/operations.html) [CONFIRMÉ] :
  - `sum`, `mean`, `count`, `coverage`, `frac`, `majority`, `quantile`, `stdev`, etc. ;
  - versions pondérées : `weighted_sum` = Σ x·c·w ; `weighted_mean` = Σ x·c·w / Σ c·w ; `weighted_frac` ; `weighted_stdev` ;
  - `default_weight` pour les poids NODATA ; `coverage_weight` pour modifier c.
  - **C'est exactement ce qu'il faut pour un « indicateur pondéré par la population »** : raster de valeur x, raster de poids w = population WorldPop.
- **Géométrie en degrés [DÉDUIT]** : en EPSG:4326, la surface d'un pixel varie avec cos(latitude). Entre 5,4°N et 13,5°S, l'écart atteint environ 2,8 %. Toute **surface** (perte forestière en km², surface bâtie) doit donc se calculer avec un **raster de surface par pixel** comme poids, ou après reprojection en projection équivalente (Mollweide ESRI:54009 ou EASE-Grid EPSG:6933).
- **H3** : voir mission 04 (résolutions 5 à 7 dans D1 ; ne jamais agréger une statistique officielle par `cellToParent`). Pour les rasters, on calcule les statistiques **sur les polygones des cellules H3** avec exactextract, exactement comme pour les provinces [DÉDUIT].

#### 2.5.2 Estimation sur petits domaines (SAE) à partir de la DHS et de covariables géospatiales

- **Surfaces modélisées de la DHS** :
  - pour chaque indicateur : raster d'estimation ponctuelle **et** raster d'incertitude à 5×5 km, statistiques de validation et diagnostics ;
  - approche bayésienne géostatistique (MBG) avec covariables ; méthode décrite dans le Spatial Analysis Report 11 (non lu) ; la RDC est dans la liste des pays.
  - Sources : [spatialdata.dhsprogram.com/modeled-surfaces](https://spatialdata.dhsprogram.com/modeled-surfaces/) (403 en direct), [rti.org](https://www.rti.org/publication/dhs-program-modeled-surfaces-spatial-datasets), [SAR14](https://www.dhsprogram.com/pubs/pdf/SAR14/SAR14.pdf) [SECONDAIRE].
  - Conditions d'usage non lues [NON VÉRIFIÉ]. **Le dépôt Spatial Data Repository dépendait de l'USAID** : sa pérennité est à vérifier.
- **Coordonnées DHS déplacées** : jusqu'à 2 km en zone urbaine, 5 km en zone rurale et 10 km pour 1 % des grappes rurales, dans le même pays et la même région (admin 2 si possible depuis 2009) — [dhsprogram.com/Methodology/GPS-Data.cfm](https://dhsprogram.com/Methodology/GPS-Data.cfm) [SECONDAIRE : extrait]. Les covariables doivent donc être lissées : moyenne dans un tampon de 2 à 5 km, pas valeur au point.
- **SUMMER** (R, v2.0.0, CRAN, 01/2025, Wakefield *et al.*) :
  - `smoothArea` correspond au modèle de **Fay-Herriot** (lissage des estimations directes pondérées par le plan de sondage, avec option spatiale par matrice d'adjacence) ;
  - `smoothUnit` correspond aux modèles au niveau des unités ; inférence par **INLA** ;
  - à l'origine pour la mortalité infanto-juvénile infranationale.
  - Sources : [vignette SAE (CRAN)](https://cran.r-project.org/web/packages/SUMMER/vignettes/small-area-estimation.html), [R Journal 2025](https://journal.r-project.org/articles/RJ-2025-005/RJ-2025-005.pdf) [SECONDAIRE : extraits].
- **Couverture vaccinale par district** : Utazi *et al.* 2021 (*Statistics in Medicine*) comparent modèles discrets et continus (processus gaussiens) ; les modèles continus sont meilleurs sur le Kenya et le Malawi — [eprints.soton.ac.uk/447509](https://eprints.soton.ac.uk/447509/1/Statistics_in_Medicine_2021_Utazi_District_level_estimation_of_vaccination_coverage_Discrete_vs_continuous_spatial.pdf) [SECONDAIRE].
- **Pour rdcdata [DÉDUIT]** :
  1. publier d'abord les **estimations directes** de l'EDS (DHS) et de la MICS par province, avec leur IC (nature `enquete_directe`) ;
  2. puis **réutiliser** les surfaces modélisées publiées par la DHS, WorldPop ou l'IHME quand la licence le permet (nature `modelise`, `producteur` ≠ rdcdata) ;
  3. ne produire **ses propres SAE** (Fay-Herriot par zone de santé) qu'en P3, avec revue par un statisticien externe, sous le drapeau SDMX `G` (expérimental).
  - L'ETL Python peut appeler R/INLA dans un conteneur séparé, ou utiliser un équivalent Python (PyMC). **Non testé.**

#### 2.5.3 Incertitude

- **On ne somme pas des bornes d'intervalles [DÉDUIT, principe statistique général].** La somme des bornes inférieures par pixel donne un intervalle beaucoup trop large pour une province, car les erreurs ne sont pas parfaitement corrélées. Sans échantillons a posteriori, il faut :
  1. reprendre les **totaux administratifs du producteur**, comme `admin.zip` de WOPR v5.0, qui donne les totaux par province et zone de santé ;
  2. ou publier un indicateur d'incertitude **relative médiane pondérée** des îlots, explicitement nommé comme tel ;
  3. ou demander à WorldPop les échantillons a posteriori ou des intervalles agrégés.
- **Écart entre sources** : pour une même grandeur (population 2026 d'une province), on publie min, max et médiane de WOPR v5.0, WorldPop Global2, GHS-POP et des projections officielles, avec le type d'incertitude `plage_intersources`.
- **Couverture valide** : la part de la surface de l'unité couverte par des pixels valides (`coverage` d'exactextract sur le masque de données). Elle est cruciale pour VIIRS (nuages) et pour les jeux partiels (GRID3 Kongo-Central incomplet, Open Buildings avec zones omises).

#### 2.5.4 Outils et plateformes

- **Python** : rasterio, rioxarray/xarray, exactextract, geopandas, DuckDB (spatial), h3, pyarrow ; **COG** comme format de stockage raster (CHIRPS v3 est déjà livré en COG [CONFIRMÉ]).
- **Google Earth Engine** :
  - chaque projet Cloud doit être enregistré **commercial ou non commercial** ;
  - le non-commercial exige une **vérification** et une revérification périodique, avec des quotas gratuits (mode restreint une fois le quota épuisé) ;
  - **les utilisateurs employés ou mandatés par un gouvernement pour un travail opérationnel, les entreprises et les startups financées doivent utiliser un projet commercial payant**.
  - Source : [developers.google.com/earth-engine/guides/access](https://developers.google.com/earth-engine/guides/access) [CONFIRMÉ].
  - **Conséquence** : un projet rdcdata mené avec ou pour l'État congolais risque d'être « commercial » au sens de Google. Il faut **ne pas dépendre de GEE dans la chaîne de production** et le garder pour l'exploration.
- **Microsoft Planetary Computer** :
  - le **Hub (JupyterHub) a été retiré le 06/06/2024** — [github.com/microsoft/PlanetaryComputer/discussions/347](https://github.com/microsoft/PlanetaryComputer/discussions/347) [SECONDAIRE : titre] ;
  - l'API STAC de métadonnées est ouverte sans compte ; les fichiers sur Azure Blob exigent un jeton SAS (obtenu sans compte) — [planetarycomputer.microsoft.com/docs/concepts/sas](https://planetarycomputer.microsoft.com/docs/concepts/sas) [SECONDAIRE : extrait] ;
  - aucune confirmation datée de fin 2026 sur la disponibilité du catalogue public [NON VÉRIFIÉ].
- **STAC** : quatre spécifications (Item, Catalog, Collection, API) ; une Collection porte l'étendue, la **licence** et les fournisseurs — [stacspec.org](https://stacspec.org/en) [CONFIRMÉ, version non affichée]. Un **catalogue STAC statique** (fichiers JSON dans R2) suffit pour décrire les rasters de rdcdata sans serveur [DÉDUIT].
- **GeoParquet** : la page officielle pointe vers la spécification **v2.0.0** (types géométriques natifs de Parquet), alors que le validateur la qualifie encore de « draft » — [geoparquet.org](https://geoparquet.org/) [CONFIRMÉ, statut ambigu]. **Recommandation** : produire du GeoParquet 1.1 (WKB et colonne `bbox`) tant que DuckDB et les lecteurs ciblés ne sont pas validés en 2.0 [DÉDUIT].
- **GADM** : « Redistribution or commercial use is not allowed without prior permission » — [gadm.org/license.html](https://gadm.org/license.html) [CONFIRMÉ]. Le SCI de Meta est fourni en GADM1 **et** en geoBoundaries ADM1 : **prendre la version geoBoundaries**.

---

## 3. Recommandations pour rdcdata.org

### 3.A Livrable (a) — Catalogue priorisé des sources alternatives

Priorités : **MVP** (T1 2027), **P2** (2027), **P3** (plus tard), **LIEN** (lien et citation seulement, pas de republication).
Volume : taille sur disque [C = confirmé par le listing ; D = déduit].
Coût de traitement : F = faible (< 5 min sur un conteneur `standard-2`), M = moyen (rasters nationaux de 100 m, `standard-4`), É = élevé (30 m multi-tuiles, séries quotidiennes, modèles bayésiens) [D].

| # | Source | Indicateurs tirés | Licence exacte | Résolution | Fréquence | Volume | Coût | Priorité | Nature |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **WorldPop/GRID3 WOPR COD v5.0** | population 2026 par province et ZS, < 5 ans, groupes âge-sexe | CC BY 4.0 [C] | îlot / 100 m | irrégulière (environ annuelle depuis 2024) | `admin.zip` 16 Ko, `gridded.tif` 47 Mo [C] | F (CSV) / M (rasters) | **MVP** | `modelise` |
| 2 | WorldPop Global2 R2025A (100 m) | population 2015-2030, pondération pour l'harmonisation | CC BY 4.0 [C] | 100 m / 1 km | annuelle (release) | environ 0,2-1 Go par année et pays [D] | M | **MVP** (pondération) / P2 (série affichée) | `modelise` |
| 3 | GHS-POP R2023A | population 1975-2030 par pas de 5 ans | CC BY 4.0 [S] | 100 m / 1 km | release pluriannuelle | 1 km : faible [D] | F | P2 | `modelise` |
| 4 | Meta HRSL 2020 | population 2020 (comparateur) | CC BY [C] | environ 30 m | **plus mise à jour** | environ 100 Mo par couche [C] | M | P2 (comparateur) | `modelise` |
| 5 | Meta RWI | richesse relative | **CC BY-NC 4.0** [C] | 2,4 km | ponctuelle (2021) | 85 Mo (93 pays) [C] | F | P2 **si rdcdata est non commercial** ; sinon LIEN | `indice_proxy` |
| 6 | Meta SCI | liens sociaux entre provinces | CC0 [C] | ADM1 (geoBoundaries) | instantanés | 465 Mo (mondial) [C] | F | P3 | `indice_proxy` |
| 7 | Google Open Buildings v3 | bâtiments détectés, surface bâtie | CC BY 4.0 **ou** ODbL [C] | polygone | ponctuelle (2023) | plusieurs Go pour la RDC [D] | É (une fois) | P2 | `mesure_teledetection` |
| 8 | Microsoft Building Footprints | idem, plus hauteur | CDLA Permissive 2.0 [C] | polygone | mises à jour irrégulières | plusieurs Go [D] | É (une fois) | P3 (contrôle croisé) | `mesure_teledetection` |
| 9 | GRID3 Settlement Extents v4 | îlots, typologie urbain/rural | **CC BY-SA 4.0** [S] | îlot | annuelle | Go [D] | M | P2 (respecter le SA) | `mesure_teledetection` |
| 10 | **VIIRS Black Marble VNP46A3/A4** | radiance, part de la population en zone éclairée | US Gov. Works [S] | 15″ (environ 500 m) | mensuelle / annuelle | environ 80 Mo par mois (zone RDC, float32) [D] | M | **MVP** (annuel) / P2 (mensuel) | `mesure_teledetection` (+ `indice_proxy`) |
| 11 | EOG VNL V2.2 | idem (séries annuelles 2012+) | CC BY 4.0 (« many ») [C] | 15″ | annuelle | idem | M | P2 (contrôle croisé) | `mesure_teledetection` |
| 12 | **USGS sites miniers est-RDC 2024-25** | sites miniers par province et substance | **CC0** [C] | point | ponctuelle | faible [D] | F | **MVP** | `mesure_teledetection` |
| 13 | IPIS sites miniers artisanaux | sites visités, substance, travailleurs | ODC-By 1.0 [C] | point | plusieurs fois par an | faible [D] | F | P2 (thème sensible) | `enquete_directe` |
| 14 | **WFP prix des marchés** | prix médians par province et produit | CC BY-IGO [C] | marché | mensuelle | 12,4 Mo [C] | F | **MVP** | `enquete_directe` |
| 15 | BACI (CEPII) | exportations miroir par produit | Etalab 2.0 [C] | national | annuelle | quelques Go (mondial) [D] | M | P2 | `estimation_internationale` |
| 16 | UN Comtrade | idem | restrictive [S] | national | — | — | — | LIEN | — |
| 17 | **Hansen GFC v1.13** | perte de couvert arboré par an (2001-2025), couvert 2000 | CC BY 4.0 [C] | 30 m | annuelle | environ 9 tuiles 10°×10° par couche [D] | É (une fois par an) | **MVP** | `mesure_teledetection` |
| 18 | Alertes intégrées GFW | alertes de déforestation hebdomadaires | non vérifiée | 10-30 m | hebdomadaire | — | É | P3 | `mesure_teledetection` |
| 19 | Moteurs de perte WRI/GDM v1.3 | part de la perte par moteur | non vérifiée | 1 km | annuelle | faible | F | P2 (si licence ok) | `modelise` |
| 20 | Tourbières (Crezee 2022) | surface de tourbière, carbone | non vérifiée | raster (≈ 50 m ?) [NON VÉRIFIÉ] | ponctuelle | faible | F | P2 | `modelise` |
| 21 | WDPA | aires protégées | **restrictive** [C] | polygone | mensuelle | — | — | **LIEN** (sauf autorisation écrite) | — |
| 22 | GBIF | occurrences, richesse observée | CC0 / CC BY / CC BY-NC (par jeu) [S] | point | continue | Go [D] | M | P3 | `mesure_terrain` (+ `U` : échantillonnage non probabiliste) |
| 23 | **CHIRPS v3** | pluie mensuelle et annuelle, anomalies | CC BY 4.0 [C] | 0,05° | pentade (prélim. J+2) / mensuelle | environ 0,6 Mo par mois (zone RDC) [D] | F | **MVP** | `modelise` (fusion satellite-stations) |
| 24 | **ERA5** | température, jours de chaleur | CC-BY [C] | 0,25° | horaire, J+5 | faible (zone RDC) [D] | F | **MVP** (température annuelle) | `modelise` (réanalyse) |
| 25 | CMIP6 (réduit d'échelle) | projections 2050 | non vérifiée | 0,25° [NON VÉRIFIÉ] | — | moyen | M | P3 | `modelise` (scénario `F`) |
| 26 | GRDC | débits | **recherche seulement, pas de redistribution** [C] | station | — | — | — | LIEN | — |
| 27 | DAHITI / Hydroweb | niveaux d'eau altimétriques | non vérifiée | point virtuel | environ 10-35 jours | faible | F | P3 | `mesure_teledetection` |
| 28 | EM-DAT | catastrophes | **pas de redistribution** [S] | événement | continue | — | — | LIEN | — |
| 29 | OpenAQ | PM2,5 | selon le fournisseur [C] | capteur | horaire | faible | F | P3 (aucun capteur vérifié) | `mesure_terrain` |
| 30 | **OMS / OMS AFRO sitreps, DON, mpox** | cas et décès hebdomadaires par province et ZS | publications CC BY-NC-SA 3.0 IGO ; jeux data.who.int CC BY 4.0 (sauf mention) [C/S] | province / ZS | hebdomadaire | faible (extraction PDF) | M (PDF) | **MVP** (tableau « épidémies en cours ») | `surveillance` (statut `P`) |
| 31 | ProMED | — | abonnement [S] | — | — | — | — | **Exclu** | — |
| 32 | SNIS / DHIS2 | données de routine | convention requise | ZS / AS | mensuelle | — | — | P2 (après convention) | `administratif` |
| 33 | Surfaces modélisées DHS | indicateurs EDS à 5 km et par province | non vérifiée | 5 km | par enquête | faible | F | P2 | `modelise` |
| 34 | Couverture vaccinale ECV 2023 (Southampton) | DTP1-3, VAR1, zéro dose par ZS | non vérifiée | 1 km | ponctuelle | faible | F | P2 | `modelise` |
| 35 | Google / Apple / Meta mobilité | — | archives | — | **arrêtés (2022)** | — | — | Exclu (P3 archive) | — |

### 3.B Livrable (b) — Méthodologie standard « raster → indicateur provincial »

**Étape 0 — Fiche de source (avant tout code).**
Créer l'entrée `source` (schéma de la mission 01) avec :
- licence SPDX et URL versionnée de la licence ;
- `redistribution` (full | aggregate_only | none), `commercial_reuse` ;
- modèle d'attribution recopié **mot pour mot**, par exemple « Source: Hansen/UMD/Google/USGS/NASA » ;
- DOI ou version du producteur ;
- avertissements (*caveats*) du producteur recopiés.

**Aucune ingestion sans licence vérifiée et datée.**

**Étape 1 — Acquisition (Container ETL, idempotente).**
- Interroger STAC si possible (Planetary Computer, Earth Search) ; sinon HTTP direct.
- Écrire le fichier brut immuable dans `r2://…/brut/{source}/{version}/{fichier}` avec `sha256`, taille, `Last-Modified` et date de récupération (table `instantane`, mission 01).
- Ne jamais retélécharger un fichier dont le `sha256` est connu.

**Étape 2 — Normalisation raster.**
- Découper sur l'emprise de la RDC plus un tampon de 0,1°, puis convertir en **COG** : tuiles internes de 512 px, compression DEFLATE ou ZSTD, prédicteur, aperçus. Écrire dans `r2://…/raster/{source}/{version}/{variable}/{periode}.tif`.
- **Garder la grille native** (pas de rééchantillonnage). Les **vecteurs** sont reprojetés dans le CRS du raster, jamais l'inverse.
- Pour les grandeurs de **surface** en EPSG:4326, générer une fois un raster `surface_pixel_km2` par grille (mêmes origine et pas).
- Écrire un **Item STAC** par fichier (licence, fournisseurs, `proj:*`, `raster:bands` avec nodata, unité et facteur d'échelle) dans `r2://…/stac/`.

**Étape 3 — Géométries de référence.**
- Utiliser les géométries **versionnées** de la mission 04 (`decoupage_id` : `codab-2026-v01` adm1, adm2, ZS ; H3 rés. 5-7), lues en GeoParquet depuis R2.
- Enregistrer le `decoupage_id` dans chaque sortie : les mêmes pixels agrégés sur un autre découpage donnent un autre résultat.

**Étape 4 — Choix de l'opération selon la nature de la variable** (règle codée dans un registre `methode`, pas dans le code ad hoc) :

| Type de variable | Exemple | Opération exactextract | Poids |
|---|---|---|---|
| Effectif (stock) | population, bâtiments, sites | `sum` (pondérée par la couverture) | — |
| Surface d'un phénomène binaire | perte forestière, tourbière | `weighted_sum` de l'indicatrice | `surface_pixel_km2` |
| Intensité moyenne spatiale | pluie, température | `mean` (pondérée par la couverture) | — |
| Intensité vécue par les habitants | radiance par habitant, PM2,5 exposée, chaleur | `weighted_mean` | population (WOPR v5.0 ou Global2, **même année**) |
| Part d'une catégorie | occupation du sol, urbain/rural | `frac` / `weighted_frac` | surface ou population |
| Qualité / couverture | part de pixels valides | `coverage` sur le masque nodata | — |

**Étape 5 — Calcul.**
Lancer `exact_extract(raster, polygones, ops, include_cols=["unite_id"], output="pandas")` par bloc de géométries. Pour les séries temporelles (CHIRPS mensuel, VIIRS), utiliser un cube xarray et itérer sur le temps. Exemple minimal [DÉDUIT, non exécuté] :

```python
from exactextract import exact_extract
import geopandas as gpd, rasterio

prov = gpd.read_parquet("geo/codab-2026-v01_adm1.parquet")   # depuis R2
with rasterio.open("raster/viirs-vnp46a4/v2/radiance/2025.tif") as r, \
     rasterio.open("raster/wopr-cod/v5.0/population/2026.tif") as w:
    df = exact_extract(r, prov, ["mean", "weighted_mean", "coverage"],
                       weights=w, include_cols=["unite_id"], output="pandas")
```

**Étape 6 — Contrôles automatiques (agent de validation).**
Chaque exécution produit un rapport JSON. Le run est bloquant en cas d'échec :
1. **Conservation des stocks** : la somme des unités adm1 doit égaler la somme du raster sur l'adm0, à ± 0,5 % près (fuites de bord, lacs). Pour WOPR, comparer aussi à `admin.zip`.
2. **Couverture** : alerte si `couverture_valide` < 0,9 pour une unité. Au-dessous de 0,5, la valeur n'est pas publiée (statut `L` ou `U`).
3. **Plausibilité** : bornes physiques (pluie ≥ 0, part dans [0, 1]) et variation annuelle au-delà de 3 écarts-types par rapport à l'historique, signalée à un humain.
4. **Contrôle croisé** entre sources (WOPR / Global2 / GHS-POP) : un écart supérieur à 30 % pour une province est documenté dans la note d'indicateur.
5. **Reproductibilité** : relancer sur le même `sha256` doit donner les mêmes octets Parquet (tri déterministe, versions figées par `uv.lock`).

**Étape 7 — Stockage des résultats.**
Écrire en Parquet (ZSTD) dans `r2://…/zonal/{source}/{version}/decoupage={id}/niveau={adm1|adm2|zs|h3r6|h3r7}/periode={p}/part-0.parquet`. Colonnes :

```
source_id, version_source, variable, unite_mesure, periode, decoupage_id, unite_id,
operation, methode_id, valeur, borne_inf, borne_sup, type_incertitude,
couverture_valide, n_pixels, surface_km2, poids_source, run_id, code_sha, cree_le
```

**Étape 8 — Publication.**
- Seuls les niveaux publiés au MVP (adm1, éventuellement ZS) sont copiés dans la base D1 thématique (`observation` avec `borne_inf`/`borne_sup`, mission 01 ; `nature`, `obs_status`, mission 06).
- Les niveaux fins (H3, ZS) restent dans R2, interrogeables par DuckDB-WASM ou Basin SQL (mission 02).
- Les **rasters COG eux-mêmes** sont exposés (lecture par plage depuis R2) **seulement si la licence permet la redistribution** (`redistribution = full`).

**Étape 9 — Métadonnées d'incertitude (obligatoires pour toute `nature` ∈ {modelise, indice_proxy, mesure_teledetection}).**

```
type_incertitude   : aucune | ic95_sondage | icred95_bayesien | plage_intersources
                     | incertitude_relative | non_quantifiee
borne_inf / borne_sup
incertitude_relative   (ex. médiane pondérée de pop_model_uncertainty de WOPR)
couverture_valide
annee_reference_modele (ex. 2026 pour WOPR v5.0 ; ≠ période de collecte 2019-2026)
recalage               (ex. « total national recalé sur UN WPP 2026 médiane »)
```

**Budget [DÉDUIT]** :
- environ 9 tuiles Hansen × 2 couches, plus VIIRS annuel, CHIRPS mensuel, ERA5 mensuel, WOPR et Global2, soit **quelques dizaines de Go bruts par an** dans R2 et moins de 1 Go de Parquet zonal ;
- calcul : moins de 1 h par an sur un conteneur `standard-4`, Hansen compris (traitement tuile par tuile, fenêtres rasterio).

À mesurer sur le prototype avant de figer le dimensionnement.

### 3.C Livrable (c) — Règles d'étiquetage « estimation modélisée » contre « statistique officielle »

**C1. Champ `nature` obligatoire sur chaque observation.**
On étend la liste de la mission 06 (`officiel | estimation_internationale | modélisé | calculé_rdcdata | référence_historique`) :

| `nature` | Définition | Exemples | Drapeau SDMX par défaut (CL_OBS_STATUS v2.3) |
|---|---|---|---|
| `officiel` | publié par le système statistique national (INS, ministère) | annuaire INS | `A` (ou celui de la source) |
| `administratif` | donnée de gestion ou de routine officielle, non conçue comme statistique | SNIS/DHIS2, ARPTC, CENI | `A` + note de complétude |
| `enquete_directe` | estimation directe pondérée d'une enquête, avec IC de sondage | EDS, MICS, ECV ; prix PAM (non représentatif → `U`) | `A` |
| `estimation_internationale` | estimation d'une organisation internationale | WDI, UN WPP, BACI | `X` |
| `surveillance` | comptes épidémiologiques provisoires | sitreps OMS | `P` |
| `mesure_terrain` | mesure physique in situ (capteur, station, observation naturaliste) non issue d'un plan de sondage | PM2,5 OpenAQ, occurrences GBIF, niveaux d'eau mesurés | `A` (+ `U` si réseau non représentatif) |
| `mesure_teledetection` | mesure physique dérivée d'un capteur, agrégée | radiance VIIRS, perte forestière, sites miniers vus par satellite, bâtiments détectés | `A` (+ `U` si couverture < 0,9) |
| `modelise` | sortie d'un modèle statistique d'une grandeur sociale ou environnementale | WOPR v5.0, GHS-POP, CHIRPS, ERA5, surfaces DHS, tourbières | `E` si le modèle vient du producteur ; `I` si rdcdata impute ; `G` si SAE propre à rdcdata ; `F` si projection |
| `indice_proxy` | grandeur utilisée **comme substitut** d'un concept qu'elle ne mesure pas directement | lumières → activité économique ; RWI → richesse | `G` |
| `calcule_rdcdata` | dérivé arithmétique d'observations ci-dessus (ratio, densité) | densité de population | hérite du statut le plus faible des entrées |
| `reference_historique` | données historiques (mission 05) | — | — |

**C2. Règles de stockage.**
- `nature`, `methode_id` et `type_incertitude` sont **NON NULL** dès que la nature est autre que `officiel` ou `administratif`.
- `borne_inf`/`borne_sup` sont obligatoires quand le producteur fournit une incertitude.
- Une **série** (`serie_id`, mission 01) n'a qu'**une seule** `nature`. Les valeurs officielles et modélisées d'un même concept sont **deux séries distinctes** dans le même agrégat, avec une dimension `SOURCE_ESTIMATION`. On ne les « recolle » jamais en une série continue.
- **Préséance** : chaque indicateur porte une liste ordonnée de séries candidates pour la « valeur de référence » affichée par défaut. Par défaut : officiel de moins de 5 ans, puis `enquete_directe`, puis `modelise`. Ce choix est **paramétrable par indicateur** et documenté sur la fiche.

**C3. Règles d'affichage (FR / LN / SW / EN).**
- **Badge** sur chaque valeur ou carte : « Statistique officielle », « Estimation modélisée », « Mesure satellitaire », « Indicateur indirect », « Données provisoires de surveillance ». Le libellé est traduit, avec une infobulle renvoyant à la méthode.
- **Graphiques** : trait plein pour officiel et enquête ; **trait pointillé et zone d'incertitude ombrée** pour modélisé et proxy. **Cartes** : hachures ou trame pour les unités dont la couverture est inférieure à 0,9 ou l'incertitude relative supérieure à un seuil à fixer.
- **Arrondis** : population modélisée arrondie au millier au niveau provincial, à la centaine pour une ZS ; jamais d'unités (WorldPop : « values contain decimals »).
- **Classements** : aucun classement de provinces sur une valeur modélisée sans afficher les intervalles. Si les intervalles se chevauchent, afficher « non distinguables ».
- **Mention obligatoire** sur toute page de population : « Dernier recensement : 1984. Les chiffres présentés sont des projections ou des estimations modélisées » et, pour WOPR v5.0, « estimations opérationnelles, non officielles ; total national recalé sur la projection ONU WPP 2026 » (formulation du producteur).

**C4. API et exports.**
- Tout export CSV, JSON ou Parquet contient `nature`, `obs_status`, `borne_inf`, `borne_sup`, `type_incertitude`, `methode_id`, `source_id` et l'attribution.
- Un paramètre `?nature=` permet de filtrer.
- Les sources sous licence non commerciale (RWI) sont servies **avec leur licence propre** (champ `licence` par observation) et **exclues des exports « tout-en-un »** placés sous une licence unique.

### 3.D Recommandations numérotées

1. **Intégrer WOPR v5.0 dès le MVP** pour la population par province et ZS (à partir de `admin.zip`, 16 Ko), nature `modelise`, drapeau `E`. Afficher à côté COD-PS et la projection INS. *Justification* : couverture nationale 2026, CC BY 4.0, totaux par ZS fournis (note de version v5.0).
2. **Créer une page « comparateur de sources de population »** (WOPR v5.0, Global2 R2025A, GHS-POP, HRSL 2020, COD-PS, INS), avec la plage entre sources comme incertitude. *Justification* : écarts supérieurs à 60 % entre grilles en RDC (Hierink 2022) ; aucune grille n'est « la meilleure ».
3. **Écrire le module ETL `raster_zonal`** (étapes 1-9) une seule fois et le réutiliser pour tous les rasters : exactextract (Apache-2.0) pour les fractions et les poids, COG et STAC dans R2, Parquet partitionné. *Justification* : doc exactextract ; mission 02 (R2, Containers).
4. **Ajouter au modèle de données** (missions 01 et 06) : la liste étendue `nature`, `type_incertitude`, `methode_id`, `couverture_valide`, `annee_reference_modele`, `recalage`, ainsi qu'une table `methode` (fiche méthodologique versionnée, avec code et références).
5. **Indicateurs satellitaires du MVP** : perte de couvert arboré annuelle 2001-2025 (Hansen v1.13, crédit obligatoire, moyenne mobile sur 3 ans proposée, avertissement « pas une estimation d'aire officielle ») ; radiance VIIRS annuelle et part de la population en zone éclairée ; pluie annuelle et anomalie (CHIRPS v3) ; température moyenne (ERA5) ; sites miniers USGS (CC0).
6. **Passer à CHIRPS v3 immédiatement** : la v2 n'est produite que jusqu'à fin 2026. Mettre à jour la fiche de licence (CC BY 4.0 et non CC0).
7. **Ne pas republier WDPA, EM-DAT, GRDC, GADM ni Comtrade brut** : liens et citations seulement. Écrire à l'UNEP-WCMC pour un indicateur agrégé « % de superficie protégée », et utiliser BACI (Etalab 2.0) pour le commerce miroir.
8. **Statuer sur le caractère non commercial de rdcdata** avant d'utiliser le RWI (CC BY-NC), les publications OMS (CC BY-NC-SA IGO) et GBIF CC BY-NC. En attendant, isoler ces séries avec leur licence propre.
9. **Gérer le partage à l'identique** (GRID3 Settlement Extents, CC BY-SA 4.0 ; ODbL si l'on choisit cette option pour Open Buildings) : séparer ces couches dans des fichiers dédiés sous leur licence. **Pour Open Buildings, choisir CC BY 4.0.**
10. **Tableau de bord « épidémies en cours »** : extraction des sitreps OMS / OMS AFRO (comptes par province et semaine), statut `P`, nature `surveillance`, date du bulletin, aucune donnée individuelle. Surveiller le point d'accès DON (non documenté officiellement) sans en dépendre. Pas de ProMED.
11. **Ne pas utiliser Google Earth Engine en production** : le statut commercial est probable pour un travail opérationnel avec l'État. Préférer le téléchargement direct ou STAC et le calcul dans les Containers.
12. **Conventions de données à engager** (hors technique) : SNIS/DHIS2 (ministère de la Santé), RVF et CICOS (niveaux du fleuve à Kinshasa), ARPTC (ventilation provinciale), INS/BCR (partenariat sur les estimations modélisées), WorldPop (échantillons a posteriori ou intervalles agrégés par province).
13. **SAE propre à rdcdata seulement en P3**, avec revue externe et drapeau `G`. D'abord les estimations directes EDS/MICS avec IC, puis la réutilisation des surfaces DHS et WorldPop publiées.
14. **Chaque nouvelle source passe par un « agent de validation »** : il relit la licence à la date d'ingestion, vérifie les contrôles automatiques de l'étape 6 et compare au moins une valeur à la publication du producteur. Son rapport est archivé avec le `run_id`.

---

## 4. Risques et points d'attention

- **Sensibilité politique des chiffres de population** [DÉDUIT] : en l'absence de recensement, une estimation provinciale peut être lue comme un argument électoral ou budgétaire. Les badges, intervalles et mentions « non officiel » (C3) sont une protection indispensable. Ne jamais ventiler les estimations par ethnie (règle de la mission 05).
- **Le total national n'est pas indépendant** : WOPR v5.0 est recalé sur le WPP 2026 de l'ONU. Si le WPP se trompe, toutes les provinces se trompent dans la même proportion.
- **Biais des données d'entrée** : tailles de ménage gonflées dans les campagnes de moustiquaires ; 5 provinces sans données d'entraînement (Kasaïs, Lualaba, Nord-Ubangi) ; déplacements de population (est de la RDC, Ebola) non modélisés.
- **Ruptures de version** : grille WOPR v1-v3 non alignée sur v4-v5 ; Hansen non retraité avant 2011 ; IPIS change la définition d'« enfant » en 2025 ; CHIRPS v2 → v3. Il faut un drapeau `B` et des notes de rupture systématiques.
- **Dépendance aux fournisseurs privés** : Meta (HRSL arrêté), Google et Apple (mobilité arrêtée), Planetary Computer (Hub retiré), GHSL (site indisponible le jour de la recherche), dépôt DHS lié à l'USAID. Il faut **archiver dans R2 chaque instantané utilisé**, dans la mesure où la licence le permet.
- **Licences « en cascade »** : NC (RWI, OMS, GBIF partiel), SA (GRID3 Settlement Extents), interdiction de redistribution (WDPA, EM-DAT, GRDC, GADM, Comtrade). Un export « tout-en-un » sous CC BY violerait ces conditions.
- **Erreur écologique et faux sentiment de précision** : un raster à 100 m n'est pas une mesure à 100 m. Publier au maximum au niveau de la ZS, jamais à l'aire de santé (mission 04).
- **Aires et comptage de pixels** : Hansen déconseille explicitement d'estimer des surfaces « définitives » à partir de comptes de pixels. L'indicateur doit être étiqueté comme mesure satellitaire et non comme statistique de superficie.
- **Données sanitaires** : délais de notification (le sitrep mpox signale des retards en RDC), PDF hétérogènes, petits effectifs. Risque de stigmatisation des zones de santé touchées par une épidémie.
- **Thèmes sécuritaires** (IPIS : groupes armés sur les sites miniers) : danger pour les personnes si les données sont trop fines. Publier en agrégé seulement.
- **Coût caché** : rasters à 30 m sur 2,3 millions de km² et PDF d'épidémies à extraire chaque semaine. Prévoir de la supervision humaine.

---

## 5. Questions ouvertes

1. **Statut juridique de rdcdata** (association à but non lucratif ? entreprise ? partenariat public ?) : il conditionne le RWI, les publications OMS, GBIF NC et l'enregistrement Earth Engine.
2. Quels **totaux provinciaux d'entrée** WorldPop Global2 R2025A utilise-t-il pour la RDC ? Il faut lire la note de version R2025A.
3. WorldPop peut-il fournir des **échantillons a posteriori** ou des **intervalles agrégés** par province et ZS pour la v5.0 ? Le contenu exact des colonnes d'`admin.zip` est à lire à l'ingestion.
4. **Géométrie de référence** pour les statistiques zonales : COD-AB 2026 (dérivée de GRID3 v8) ou aires de santé GRID3 v6.0 utilisées par WOPR ? Les totaux par ZS de WOPR et ceux recalculés sur la COD-AB peuvent différer.
5. **Seuils de publication** : couverture valide minimale (0,5 ? 0,9 ?), incertitude relative maximale pour afficher une valeur modélisée de ZS. À fixer avec un statisticien.
6. Licences **non vérifiées** à confirmer : alertes GFW, moteurs WRI/GDM, carte des tourbières (St Andrews), surfaces DHS, couverture vaccinale ECV (Southampton), DAHITI/Hydroweb, GDACS, CMIP6 (NEX-GDDP), CAMS, GRID3 Health Facilities v10.
7. Existe-t-il une **série officielle des niveaux du fleuve à Kinshasa** (RVF) publiable ?
8. L'**Africa CDC** publie-t-il un bulletin hebdomadaire structuré (CSV) ? Quelle source primaire pour le bilan Ebola Bundibugyo 2026 ?
9. GeoParquet **2.0** est-il lu correctement par DuckDB (version utilisée dans l'ETL) et par les outils du front ? Sinon, figer la v1.1.
10. Faut-il un **indicateur de lumières nocturnes mensuel** (VNP46A3, sensible aux nuages) ou seulement annuel au MVP ?
11. L'UNEP-WCMC accepterait-il un indicateur agrégé « % de superficie protégée » téléchargeable ?

---

## 6. Sources (URL réellement consultées)

### Lues (statut : lue)

| URL | Statut |
|---|---|
| https://hub.worldpop.org/project/categories?id=3 | lue |
| https://www.worldpop.org/methods/populations/ | lue |
| https://data.worldpop.org/repo/wopr/COD/population/ | lue (listing) |
| https://data.worldpop.org/repo/wopr/COD/population/v5.0/ | lue (listing) |
| https://data.worldpop.org/repo/wopr/COD/population/v5.0/COD_population_v5_0_README.pdf | lue (texte extrait) |
| https://data.worldpop.org/repo/wopr/COD/population/v4.3/COD_population_v4.3_README.pdf | lue (texte extrait) |
| https://grid3.org/news/popestimates-drc-survey | lue |
| https://data.humdata.org/api/3/action/package_search (une requête : Meta HRSL, RWI, SCI, Commuting Zones, Movement Range, WFP prix RDC, COD-PS) | lue (métadonnées) |
| https://sites.research.google/gr/open-buildings/ | lue |
| https://github.com/microsoft/GlobalMLBuildingFootprints | lue |
| https://assets-eu.researchsquare.com/files/rs-1514074/v1/8b1f0c0a-be3c-4989-a9d3-64489ad8df78.pdf (Hierink *et al.*, prépublication) | lue (texte extrait) |
| https://eogdata.mines.edu/products/vnl/ | lue |
| https://ipisresearch.be/home/maps-data/open-data/ | lue |
| https://www.usgs.gov/data/mine-sites-eastern-provinces-democratic-republic-congo-interpreted-2024-2025-high-resolution | lue |
| https://storage.googleapis.com/earthenginepartners-hansen/GFC-2024-v1.12/download.html | lue |
| https://storage.googleapis.com/earthenginepartners-hansen/GFC-2025-v1.13/download.html | lue |
| https://www.protectedplanet.net/en/legal | lue |
| https://www.chc.ucsb.edu/data/chirps3 | lue |
| https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels | lue |
| https://grdc.bafg.de/data/data_portal/ | lue |
| https://docs.openaq.org/about/terms | lue |
| https://www.who.int/about/policies/publishing/copyright | lue |
| https://isciences.github.io/exactextract/ | lue |
| https://isciences.github.io/exactextract/operations.html | lue |
| https://github.com/isciences/exactextract | lue |
| https://developers.google.com/earth-engine/guides/access | lue |
| https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 | lue |
| https://gadm.org/license.html | lue |
| https://geoparquet.org/ | lue |
| https://stacspec.org/en | lue |
| https://ai.meta.com/ai-for-good/datasets/relative-wealth-index/ | lue |

### Inaccessibles ou sans contenu lisible (statut : inaccessible)

| URL | Statut |
|---|---|
| https://data.humdata.org/dataset/cod-population-density-maps-and-demographic-estimates | inaccessible (403) |
| https://human-settlement.emergency.copernicus.eu/download.php | inaccessible (redirection « temporary unavailability ») |
| https://data.jrc.ec.europa.eu/collection/ghsl | inaccessible (même redirection) |
| https://pmc.ncbi.nlm.nih.gov/articles/PMC11920052/ | inaccessible (page de vérification anti-robot) |
| https://www.nature.com/articles/s41467-025-56906-7 | inaccessible (503) |
| https://www.earthdata.nasa.gov/data/catalog/laads-vnp46a3-2 | inaccessible (403) |
| https://www.earthdata.nasa.gov/engage/open-data-services-software-policies/data-use-guidance | inaccessible (403) |
| https://ipisresearch.be/mapping/webmapping/drcongo/v6/ | sans contenu (application JS) |
| https://data.globalforestwatch.org/datasets/gfw::tree-cover-loss/about | sans contenu (application JS) |
| https://www.gbif.org/terms/licences | inaccessible (403) |
| https://doc.emdat.be/docs/legal/terms-of-use/ | inaccessible (404) |
| https://www.gdacs.org/About/termsofuse.aspx | inaccessible (404) |
| https://wcrp-cmip.org/cmip-data-access/ | inaccessible (403) |
| https://spatialdata.dhsprogram.com/modeled-surfaces/ | inaccessible (403) |
| https://planetarycomputer.microsoft.com/docs/overview/about/ | sans contenu (titre seul) |

### Vues seulement en extrait de moteur de recherche (non lues en entier) [SECONDAIRE]

- https://developers.google.com/earth-engine/datasets/catalog/WorldPop_GP_100m_R2025A_v1_pop
- https://data.worldpop.org/repo/prj/Global_2015_2030/R2025A/doc/Global2_Release_Statement_R2025A_v1.pdf
- https://developers.google.com/earth-engine/datasets/catalog/JRC_GHSL_P2023A_GHS_POP
- https://registry.opendata.aws/ghs-pop/
- https://www.nature.com/articles/s41467-025-56906-7 (abrégé via PubMed/ResearchGate)
- https://www.earthdata.nasa.gov/data/catalog/laads-vnp46a2-2 ; https://catalog.data.gov/dataset/viirs-npp-lunar-brdf-adjusted-nighttime-lights-monthly-l3-global-15-arc-second-linear-lat-
- https://ciesin.columbia.edu/news/new-settlement-block-data-released-democratic-republic-congo ; https://academiccommons.columbia.edu/doi/10.7916/pm7h-dc90/download
- https://developers.google.com/earth-engine/datasets/catalog/UMD_hansen_global_forest_change_2025_v1_13
- https://developers.google.com/earth-engine/datasets/catalog/projects_landandcarbon_assets_wri_gdm_drivers_forest_loss_1km_v1_3_2001_2025
- https://www.globalforestwatch.org/blog/data-and-tools/integrated-deforestation-alerts
- https://www.nature.com/articles/s41561-022-00966-7 ; https://research-portal.st-andrews.ac.uk/en/datasets/mapping-peat-thickness-and-carbon-stocks-of-the-central-congo-bas/
- https://gbif.org/citation-guidelines ; https://data-blog.gbif.org/post/gbif-occurrence-license-processing/
- https://dahiti.dgfi.tum.de/9370/ ; https://hess.copernicus.org/articles/26/1857/2022/hess-26-1857-2022.html
- https://doc.emdat.be/docs/additional-resources-and-tutorials/faq ; https://doc.emdat.be/docs/legal/database-license-agreement/
- https://eos.org/articles/cheap-sensors-provide-missing-air-quality-data-in-african-cities ; https://epic.uchicago.edu/news/democratic-republic-of-the-congo-gains-access-to-air-pollution-data/
- https://data.who.int/redirect-pages/footer/learn-more/terms-and-conditions ; https://data360files.worldbank.org/data360-data/datasetmetadata/WHO_GHO.pdf
- https://www.who.int/api/news/diseaseoutbreaknews/sfhelp
- https://cdn.who.int/media/docs/default-source/_sage-2026/multi-country-outbreak-of-mpox--external-situation-report_67.pdf ; https://ourworldindata.org/grapher/monkeypox
- https://afro.who.int/sites/default/files/2026-09/Week%2034%20Situation%20Report_0.pdf ; https://www.afro.who.int/sites/default/files/2026-04/Bulletin%20trimestriel_%20janvier-mars_2026_Cluster%20EPR%20DRC.pdf
- https://isid.org/futureofpromed/ ; https://www.promedmail.org/freemium-welcome
- https://dhis2.org/?p=8768
- https://www.worldpop.org/?p=16102 ; https://eprints.soton.ac.uk/508080 ; https://eprints.soton.ac.uk/447509/1/Statistics_in_Medicine_2021_Utazi_District_level_estimation_of_vaccination_coverage_Discrete_vs_continuous_spatial.pdf
- https://www.rti.org/publication/dhs-program-modeled-surfaces-spatial-datasets ; https://www.dhsprogram.com/pubs/pdf/SAR14/SAR14.pdf ; https://dhsprogram.com/Methodology/GPS-Data.cfm
- https://cran.r-project.org/web/packages/SUMMER/vignettes/small-area-estimation.html ; https://journal.r-project.org/articles/RJ-2025-005/RJ-2025-005.pdf
- https://github.com/microsoft/PlanetaryComputer/discussions/347 ; https://planetarycomputer.microsoft.com/docs/concepts/sas
- https://comtrade.un.org/licenseagreement.html ; https://comtradewiki.azurewebsites.net/?p=893
- https://acp.cd/economie/rdc-telecoms-77-millions-dabonnements-actifs-recenses-au-2eme-trimestre-2026-arptc/ ; https://acp.cd/economie/telecoms-kinshasa-concentre-plus-de-19-millions-dabonnements-mobiles-actifs/
- https://support.google.com/covid19-mobility/answer/9824897 ; https://arxiv.org/abs/2210.09714v1
