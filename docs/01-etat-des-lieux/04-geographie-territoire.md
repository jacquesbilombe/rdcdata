# 04 — Géographie, découpage territorial et cartographie

> Mission 04 de l'état des lieux de rdcdata.org. Rédigé le 2026-12-28.
> Convention de fiabilité utilisée dans tout le document :
> **[CONFIRMÉ]** = lu dans une source officielle ou primaire (texte de loi, métadonnées HDX, documentation officielle de l'outil) ;
> **[SECONDAIRE]** = lu dans une source secondaire (Wikipédia, Statoids, WorldStatesmen, mémoire universitaire) ;
> **[DÉDUIT]** = déduction de l'auteur, non vérifiée ; **[NON VÉRIFIÉ]** = page inaccessible ou fait non contrôlé.

---

## 1. Résumé

1. La RDC compte **25 provinces + la ville de Kinshasa** (statut de province) : Constitution du 18/02/2006, art. 2 ; chefs-lieux et limites fixés par la **loi organique n° 15/006 du 25 mars 2015** (texte intégral lu). La chaîne administrative légale est : province → ville / territoire → commune / secteur / chefferie → quartier / groupement → village (loi organique 08/016 du 7/10/2008, art. 4-5).
2. La **COD-AB 2026 d'OCHA** (v01, publiée le 18/12/2026) **n'est pas un découpage administratif pur** : adm3 = 519 **zones de santé**, adm4 = 9 566 **aires de santé** ; adm1 et adm2 sont **reconstitués par fusion (dissolve) des aires de santé GRID3**. Les P-codes passent au format `COD.001.001…` ; l'ancien code GRID3/Ministère de la Santé (`CD10`, `CD1000`…) reste dans `admN_srcid`.
3. Il existe **au moins 5 systèmes de codes concurrents** pour une même province (P-code nouveau, P-code ancien/srcid, ISO 3166-2, HASC, code du ministère de l'Intérieur/IGC), avec des **collisions dangereuses** (ex. `CD-MA` = Maniema en ISO mais `CD.MA` = Mai-Ndombe en HASC ; `CD-EQ` désignait l'ancien Équateur de 403 000 km² avant 2016).
4. Chronologie : 1886/1888 districts de l'EIC → 1910-1912 districts → 1914 quatre provinces → 1933 six provinces (limites fixées par l'arrêté royal du 8/02/1935) → 1960 six provinces → 1962-1963 21 « provincettes » + Léopoldville → 1966 douze puis huit provinces (formalisé par l'ordonnance 67-215 du 27/04/1967) → 1988 partition du Kivu (ordonnance 88-003) → 2015 vingt-six provinces.
5. **Aucune limite historique numérisée ouverte et fiable** n'a été trouvée pour 1933-1966. Mais les provinces de 1967-2015 sont **reconstructibles exactement** par agrégation des 26 provinces actuelles, et les découpages antérieurs **approximativement** par agrégation de territoires / zones de santé (méthode des « aires minimales comparables » de l'IBGE).
6. Livrable clé (§3) : un **modèle territorial versionné** (identifiant interne stable, intervalles `valid_from`/`valid_to`, hiérarchies multiples administrative / sanitaire / historique, table d'événements, tables de correspondance pondérées surface/population, codes multiples), compatible D1 sans PostGIS.
7. Cartographie : PMTiles (format v3) généré par tippecanoe ≥ 2.17, stocké dans R2, servi par un Worker (lecture par plage confirmée dans l'API R2), affiché avec MapLibre GL JS v6 ; H3 résolutions 5-7 pour la « proximité ».

---

## 2. Constats détaillés

### 2.1 Découpage administratif actuel (base juridique)

**Constitution du 18 février 2006** (texte consolidé avec la révision du 20/01/2011) — [mjp.univ-perp.fr/constit/cd2006.htm](https://mjp.univ-perp.fr/constit/cd2006.htm) [SECONDAIRE : recueil universitaire reproduisant le texte officiel]
- Art. 2 : la RDC est composée de la ville de Kinshasa et de 25 provinces dotées de la personnalité juridique ; liste nominative des 25 ; les limites des provinces et de Kinshasa sont fixées par une loi organique.
- Art. 3 : entités territoriales décentralisées (ETD) = « la ville, la commune, le secteur et la chefferie ».
- Art. 4 : création possible de nouvelles provinces et entités « par démembrement ou par regroupement ».
- Art. 226 (délai de 36 mois) révisé par la loi 11/002 du 20/01/2011 — non relu intégralement (page tronquée) [NON VÉRIFIÉ].

**Loi organique n° 15/006 du 25 mars 2015 portant fixation des limites des provinces et celles de la ville de Kinshasa** — PDF lu intégralement : [droitcongolais.info](https://www.droitcongolais.info/EN/files/128.03.15-Loi-du-25-mars-2015_Limites-de-province.pdf) ; JO numéro spécial du 28/03/2015 : [leganet.cd](https://www.leganet.cd/Legislation/JO/2015/Numeros/JOS.28.03.2015.pdf) (non ouvert). [CONFIRMÉ]
- Art. 1-2 : fixe les limites et **les chefs-lieux** des 25 provinces (liste identique à l'art. 2 de la Constitution).
- Art. 3 : les frontières nationales sont celles du **30 juin 1960**, consolidées par la loi 09/002 du 7/05/2009 (espaces maritimes).
- Art. 4 à 28 : description **littérale** des limites (rivières, lignes de faîte, droites entre sources, routes…) — **aucune coordonnée** : les limites légales ne sont pas numérisées dans la loi.
- Art. 29 : limites de la ville de Kinshasa (statut de province). Art. 30 : transfert de chef-lieu par la loi, à la majorité des 3/4 de l'assemblée provinciale ou par référendum. Art. 32 : entrée en vigueur à la promulgation.
- L'**exposé des motifs** est la meilleure source officielle sur l'histoire du découpage (voir §2.4) : six provinces de la loi fondamentale du 19/05/1960 aux limites de l'**arrêté royal du 8 février 1935** ; 21 provinces en 1962-1963 ; **ordonnance-loi 67-177 du 10/04/1967** et **ordonnance 67-215 du 27/04/1967** (retour à huit provinces) ; Constitution du 24/06/1967 (ajout de la ville de Kinshasa) ; **ordonnance-loi 82-006 du 25/02/1982** ; **ordonnance 88-003 du 20/07/1988** (Kivu → Maniema, Nord-Kivu, Sud-Kivu) ; constat qu'« aucun nouveau texte ne vint fixer les limites » des provinces de 1988.

**Loi de programmation n° 15/004 du 28 février 2015** (modalités d'installation des nouvelles provinces) : existence et objet confirmés par plusieurs sources secondaires (installation en deux phases ; décrets 15/005 et 15/006 du 13/04/2015 créant les commissions d'installation) — [leap.unep.org](https://leap.unep.org/en/countries/cd/national-legislation/decret-ndeg15005-du-13-avril-2015-determinant-lorganisation-et-le), [memoireonline](https://www.memoireonline.com/09/19/11052/m_Problematique-de-l-application-de-la-loi-de-programmation-de-26-provinces-en-RDC-Cas-de-la-provinc16.html). Texte intégral **non lu** [NON VÉRIFIÉ]. Mise en place effective : juin-juillet 2015 selon [fr.wikipedia](https://fr.wikipedia.org/wiki/Provinces_de_la_r%C3%A9publique_d%C3%A9mocratique_du_Congo) [SECONDAIRE].

**Loi organique n° 08/016 du 7 octobre 2008** (composition, organisation et fonctionnement des ETD) — PDF lu : [droitcongolais.info](https://www.droitcongolais.info/EN/files/128.10.08-Loi-du-7-octobre-2008_Entites-territoriale-decentralisees.pdf) [CONFIRMÉ]
- Art. 4 : « La province est subdivisée en villes et territoires » ; la ville en communes ; la commune en quartiers et/ou groupements incorporés ; le territoire en communes, secteurs et/ou chefferies ; le secteur ou la chefferie en groupements ; le groupement en villages.
- Art. 5 : **territoire, quartier, groupement et village** = entités **déconcentrées sans personnalité juridique** ; **ville, commune, secteur, chefferie** = ETD **avec personnalité juridique**.
- Art. 123 : les chefs-lieux de territoire deviennent villes ou communes selon les conditions de l'art. 6.

**Inventaire officiel des entités** (ministère de l'Intérieur 2017, compilé par le Laboratoire de toponymie de l'Institut géographique du Congo, IGC, présenté au GENUNG/UNGEGN 2021) — [Tableau récapitulatif](https://unstats.un.org/unsd/ungegn/sessions/2nd_session_2021/documents/GEGN.2_2021_CRP103_4b_attachment_Tableau_Recapitulatif.pdf) (lu) [CONFIRMÉ, source officielle de second rang] :

| Niveau | Total national 2017 |
|---|---|
| Provinces (y c. Kinshasa) | 26 |
| Villes | 33 |
| Territoires | 145 |
| Chefferies | 259 |
| Secteurs | 478 |
| Communes urbaines / rurales | 137 / 202 |
| Groupements / groupements incorporés | 6 053 / 87 |
| Quartiers | 2 187 |
| Villages | 78 855 |

Le même dossier contient une **liste codifiée des secteurs et chefferies** — [Codes des entités](https://unstats.un.org/unsd/ungegn/sessions/2nd_session_2021/documents/GEGN.2_2021_CRP103_4b_attachment_CODES_%20DES_ENTITES.pdf) (lu). Structure observée [DÉDUIT de l'observation des lignes] : numéro de province de 1 à 26 dans un **ordre propre** (1 Kinshasa, 2 Kongo-Central, 3 Kwango, 4 Kwilu, 5 Mai-Ndombe, 6 Équateur, 7 Nord-Ubangi, 8 Sud-Ubangi, 9 Mongala, 10 Tshuapa, 11 Tshopo, 12 Bas-Uele, 13 Haut-Uele, 14 Ituri, 15 Nord-Kivu, 16 Sud-Kivu, 17 Maniema, 18 Haut-Katanga, 19 Haut-Lomami, 20 Lualaba, 21 Tanganyika, 22 Lomami, 23 Sankuru, 24 Kasaï-Oriental, 25 [Kasaï, présumé], 26 Kasaï-Central) + `2` + n° de territoire sur 2 chiffres (ex. `2201` = territoire de Kasangulu) + type (`3` = chefferie, `4` = secteur) + rang sur 2 chiffres (ex. `2201401` = secteur de Kasangulu). **Défaut de qualité constaté** : les secteurs du territoire de Moanda (`2207`) portent les codes `2206401-2206403`, doublons de ceux de Mbanza-Ngungu. Ces codes ne sont pas des P-codes et n'ont pas d'équivalent dans la COD-AB.

Le **Référentiel géographique commun (RGC)** ([rgc.cd](https://rgc.cd)) a publié des couches zones/aires de santé avec attributs PCODE et codes DHIS2 (dernière mise à jour signalée : juin 2019) et une base des localités (2015-2016) — d'après les résultats de recherche, **site non lu** [NON VÉRIFIÉ].

### 2.2 COD-AB d'OCHA pour la RDC (lecture du cache local, aucune nouvelle requête)

Sources : `data/cache/data.humdata.org/236fbd93dc2a62a9-package_show.json` (réponse de `https://data.humdata.org/api/3/action/package_show?id=cod-ab-cod`, récupérée le 2026-12-28T22:25:10Z) et `7975fd04655eb365-cod_admin_boundaries.xlsx` (Last-Modified 18/12/2026). Page publique : [data.humdata.org/dataset/cod-ab-cod](https://data.humdata.org/dataset/cod-ab-cod). [CONFIRMÉ]

**Contenu** (notes du paquet) : « dataset version 01 », 4 niveaux : adm1 = 26 provinces ; adm2 = 165 « Territory-City / Territoire-Ville » ; **adm3 = 519 zones de santé** ; **adm4 = 9 566 aires de santé**. Méthodologie : aires de santé de *GRID3 COD – Health Areas* (CIESIN, MSPHP, GRID3 ; CC BY 4.0), modifiées avec l'OMS et revues avec les partenaires (version finale du 3/11/2026) ; **« health zones, territoires/villes and provinces are dissolved from the health areas »**. Dates : limites créées par la source le 19/08/2026, revues le 03/11/2026, valides pour la communauté humanitaire le 26/11/2026. Fréquence de mise à jour déclarée : 365 jours.

**Schéma des onglets XLSX** (vérifié) : `cod_admin0..4`, `cod_admincapitals`, `cod_adminlines`, `cod_adminpoints`. Champs par niveau N : `admN_pcode`, `admN_name`, `admN_name1..3`, `admN_type`, `admN_srcid`, + tous les champs des parents, + `version`, `updated`, `valid_from`, `valid_to`, `lang`, `lang1..3`, `area_sqkm`, `level`. Le schéma prévoit donc **4 noms par unité et 4 langues**, mais pour la RDC seuls `admN_name` et `lang='fr'` sont remplis.

**Format des P-codes** (vérifié) :

| Niveau | `pcode` (nouveau) | `srcid` (code GRID3 / MSP, ancien P-code) | Exemple |
|---|---|---|---|
| 0 | `COD` | `118` | RDC |
| 1 | `COD.001` | `CD10` | Kinshasa |
| 2 | `COD.001.001` | `CD1000` | Kinshasa (ville) |
| 3 | `COD.001.001.001` | `CD100001` | ZS Bandalungwa |
| 4 | `COD.001.001.001.001` | `CD10000101` | AS Adoula |

Le nouveau P-code est **positionnel et séquentiel** (`.001`, `.002`… dans l'ordre des anciens codes), l'ancien code est **« ISO2 + 2 chiffres par niveau »**. Les numéros séquentiels ne conservent pas les « trous » des anciens codes (ex. `CD2001`→`COD.002.001`, `CD2002`→`COD.002.002`, `CD2003`→`COD.002.003` mais `CD2005`→`COD.002.004`) : **il n'existe aucune règle arithmétique de conversion**, seule la table `pcode ↔ srcid` fait foi [DÉDUIT de l'observation].

**Incohérences internes du paquet HDX à signaler** (vérifiées) :
- Les notes disent « P-codes at every level are the GRID3 / Ministry of Health codes as delivered (CD + 2 digits per level) », alors que la colonne `pcode` du XLSX contient le format `COD.xxx` ; les codes `CD…` sont dans `srcid`.
- Les notes annoncent `adm2_type` (« Territoire 145, Ville 20 »), mais la colonne `adm2_type` est **vide** dans le XLSX (165 valeurs nulles).
- L'onglet `cod_admincapitals` porte `version = 'v02'`, `adm0_pcode = 'CD'` et des codes **anciens** (`CD1000`, `CD10`), contrairement aux autres onglets (`version = 1`, `COD`).
- Licence : `license_title` = « CC BY-IGO » mais les `caveats` disent « Licence CC BY 4.0: cite CIESIN, Columbia University, MSPHP and GRID3 ».

**Mises en garde officielles (`caveats`)** :
- « **Six health zone p-codes from v01 now identify a different zone** (CD320403, CD320404, CD320405, CD720303, CD730501, CD730604); data joined on v01 health zone p-codes must be re-linked. » Les notes listent aussi les déplacements (Kikula CD710602 et Panda CD710603 désormais sous Likasi, anciennement CD710702 et CD710505 ; Lusanga CD320403, Pay Kongila CD320404, Vanga CD320405, Lubudi CD720303, Kanzenze CD720204, Kinkondja CD730604, Malemba CD730501, Manika CD720101) ; **Kolwezi (CD7201) est un nouveau territoire/ville depuis la v01**.
- Contour national : environ **22 570 km² de lacs et rivière frontaliers hors unités** et ~4 100 km² ajoutés ailleurs par rapport à la COD-AB v01 (2019) ; des couches `_em` conservent l'ancien contour (lacs Tanganyika, Moero, Albert, Édouard inclus) utilisé par le bureau OCHA RDC.
- GRID3 signale les aires de santé du **Kongo-Central comme incomplètes** (notes de version v8.0).
- Les aires de santé « are not official administrative units » et « may change regularly ».

**Conséquences** :
- adm2 de la COD-AB = **approximation des territoires et villes par agrégation de zones de santé**, non le tracé légal de la loi 15/006. Exemples observés : `CD6107 Oïcha`, `CD6110 Butembo`, `CD6109 Beni` comme unités adm2 du Nord-Kivu ; Tshikapa (ville) absente comme adm2 (`CD9202 Kamonia` porte le chef-lieu). L'IGC compte 145 territoires + 33 villes (2017), la COD-AB 145 + 20 [DÉDUIT : écart de nomenclature à documenter].
- **adm3/adm4 de la COD-AB ≠ niveau 3 légal** (commune/secteur/chefferie) : nos libellés ne doivent jamais traduire « adm3 » par « secteur ».
- L'ancienne COD-PS (population 2019/2020) mentionne **25 petites unités urbaines adm2** sans zone de santé propre (population nulle, reportée dans une unité voisine — ex. Kolwezi CD7201 dans CD7202) — [package cod-ps-cod en cache](https://data.humdata.org/dataset/cod-ps-cod) [CONFIRMÉ]. Cela prouve que **la liste adm2 a changé entre la v01 (2019) et 2026** : une table de passage adm2 est nécessaire.

### 2.3 Découpage sanitaire (zones et aires de santé)

- **Zone de santé (ZS)** : unité opérationnelle du système de santé, composée d'environ 15-20 aires de santé ; **aire de santé (AS)** : niveau inférieur — d'après les métadonnées GRID3 citées dans les résultats de recherche ([academiccommons.columbia.edu, GRID3 COD Health Areas](https://academiccommons.columbia.edu/doi/10.7916/hb9r-8p34)) ; **pages Columbia bloquées par un anti-robot** (Anubis) : contenu lu uniquement en extraits de recherche [NON VÉRIFIÉ en direct].
- Versions GRID3 relevées dans les extraits : Health Areas v6.0 (22/08/2025), v7.0 (22 provinces), **v8.0 (26 provinces)** ; Health Zones jusqu'à v8.0, polygones des ZS créés « by dissolving health area boundaries » ; anciennes versions « not fully validated by government officials or ministries ». Méthode : cartographie participative avec les équipes cadres de zone. [SECONDAIRE]
- **Relation avec l'administratif** : dans la COD-AB 2026, l'emboîtement ZS ⊂ territoire/ville ⊂ province est **imposé par construction** (les niveaux supérieurs sont des fusions des AS). Dans la réalité administrative, une ZS peut chevaucher deux territoires [DÉDUIT : courant dans la littérature, non vérifié ici] ; la COD-PS l'affirme seulement au niveau provincial : « every zone de santé lies completely in a level 1 feature » [CONFIRMÉ].
- Compte par province (COD-AB 2026, vérifié) : de 11 ZS (Nord-Ubangi, Bas-Uele, Tanganyika) à 36 (Ituri) ; Kinshasa : 35 ZS.
- **Codes sanitaires** : code GRID3/MSP (`CD` + 2 chiffres par niveau, aussi présents dans les anciennes tables COD-PS sous la forme `CD2001ZS01`) ; identifiants DHIS2 (SNIS) mentionnés pour les couches RGC — [NON VÉRIFIÉ]. Les données sanitaires (SNIS/DHIS2, PEV, enquêtes) sont publiées par **ZS**, pas par territoire : la hiérarchie sanitaire est une hiérarchie de premier rang pour rdcdata.

### 2.4 Histoire du découpage (avec filiation)

Sources principales : exposé des motifs de la loi 15/006 [CONFIRMÉ, officiel] ; [Statoids](https://www.statoids.com/ucd.html), [en.wikipedia — Provinces of the DRC](https://en.wikipedia.org/wiki/Provinces_of_the_Democratic_Republic_of_the_Congo), [Districts of the Congo Free State](https://en.wikipedia.org/wiki/Districts_of_the_Congo_Free_State), [Districts of the Belgian Congo](https://en.wikipedia.org/wiki/Districts_of_the_Belgian_Congo), [WorldStatesmen 1960-1966](https://worldstatesmen.org/Congo-K_Provinces_1960-1966.html), [fr.wikipedia](https://fr.wikipedia.org/wiki/Provinces_de_la_r%C3%A9publique_d%C3%A9mocratique_du_Congo) [SECONDAIRE]. **Les sources secondaires divergent sur plusieurs dates** : chaque divergence est signalée.

| # | Version (id proposé) | Période | Unités | Texte / source | Fiabilité |
|---|---|---|---|---|---|
| H1 | `eic-1886` | 1886 | 9 districts : Banana, Boma, Matadi, Lukungu, Léopoldville, Kinshasa, Bangala, Stanley-Falls, Lubuku-Kasaï | décret du 3/09/1886 | SECONDAIRE |
| H2 | `eic-1888` | 1888-1895 | 11 districts : Banana, Boma, Matadi, Cataractes, Stanley-Pool, Kasaï, Équateur, Ubangi-Uele, Aruwimi-Uele, Stanley-Falls, Lualaba (+ Kwango 10/06/1890) | décret du 1/08/1888 | SECONDAIRE |
| H3 | `eic-1895` | 1895-1910 | 15 districts (Aruwimi-Uele → Uele + Aruwimi ; Lac Léopold II, Bangala, Ubangi…) ; Stanley-Falls → Province Orientale (15/07/1898) | — | SECONDAIRE |
| H4 | `cb-1910` | 1910-1912 | 12 districts ; Banana, Boma, Matadi, Cataractes → Bas-Congo ; Katanga (vice-gouvernement, rattaché au 1/09/1910) | — | SECONDAIRE |
| H5 | `cb-1912` | 1912-1914 | 22 districts (Bas-Congo, Moyen-Congo, Lac Léopold II, Équateur, Lulonga, Bangala, Ubangi, Bas-Uele, Haut-Uele, Aruwimi, Stanleyville, Lowa, Ituri, Maniema, Kivu, Sankuru, Kasaï, Kwango, Lomami, Tanganika-Moero, Haut-Luapula, Lulua) | arrêté royal du 28/03/1912 | SECONDAIRE |
| H6 | `cb-1914` | 1914-1933 | 4 provinces : Congo-Kasaï, Équateur, Orientale, Katanga (Congo-Kasaï vice-gouvernement seulement en 1919 ; en.wikipedia date le passage à 4 provinces de 1919) | arrêté royal du 28/07/1914 | SECONDAIRE |
| H7 | `cb-1933` | 1933-1960 | 6 provinces nommées d'après leur chef-lieu : Léopoldville, Coquilhatville, Stanleyville, Costermansville, Élisabethville, Lusambo ; renommées en **1947** Léopoldville, Équateur, Orientale, Kivu, Katanga, Kasaï. Limites fixées par **l'arrêté royal du 8/02/1935** | réforme de 1933 (Statoids : 1/10/1933 ; en.wikipedia : 1932) ; AR 8/02/1935 | 1935 : CONFIRMÉ (loi 15/006) ; reste SECONDAIRE |
| H8 | `rc-1960` | 30/06/1960 - 1962 | 6 provinces : Léopoldville, Équateur, Orientale, Kivu, Katanga, Kasaï | loi fondamentale du 19/05/1960 | CONFIRMÉ (loi 15/006) |
| H9 | `rc-1963` | 1962-1966 | 21 provinces (« provincettes ») + Léopoldville (capitale), voir filiation ci-dessous | lois du 9/03 et du 27/04/1962 modifiant la loi fondamentale ; Constitution de Luluabourg du 1/08/1964 (loi organique jamais prise) | partiellement CONFIRMÉ (loi 15/006) |
| H10 | `rc-1966a` | 25/04/1966 - 12/1966 | 12 provinces | décret présidentiel (en.wikipedia : 6/04/1966 ; WorldStatesmen : 25/04/1966) | SECONDAIRE, dates divergentes |
| H11 | `rc-1967` | 12/1966 ou 04/1967 - 1988 | 8 provinces + ville de Kinshasa (Bandundu, Bas-Congo, Équateur, Kasaï-Occidental, Kasaï-Oriental, Katanga, Kivu, Orientale) ; appelées **régions** sous le Zaïre (renommages 1971-1972 : Bas-Zaïre, Haut-Zaïre, Shaba) | annonce 24-28/12/1966 [SECONDAIRE] ; **ordonnance-loi 67-177 du 10/04/1967 et ordonnance 67-215 du 27/04/1967** [CONFIRMÉ] ; Constitution du 24/06/1967 ; ordonnance-loi 82-006 du 25/02/1982 | mixte |
| H12 | `zr-1988` | 20/07/1988 - 2015 | 10 provinces + Kinshasa : Kivu → Maniema, Nord-Kivu, Sud-Kivu ; renommages de 1997 (Bas-Congo, Orientale, Katanga) | **ordonnance 88-003 du 20/07/1988** | CONFIRMÉ (loi 15/006). Statoids date à tort la partition du 8/10/1997 |
| H13 | `rdc-2015` | 2015 - | 25 provinces + Kinshasa | Constitution 2006 art. 2 ; loi 15/004 du 28/02/2015 ; loi organique 15/006 du 25/03/2015 | CONFIRMÉ |

Autres faits utiles : capitale déplacée de Boma à Léopoldville en 1929 ; renommages de villes au 1/07/1966 (Léopoldville → Kinshasa, Stanleyville → Kisangani, Élisabethville → Lubumbashi, Coquilhatville → Mbandaka, Banningville → Bandundu, Bakwanga → Mbuji-Mayi, Luluabourg → Kananga, Costermansville → Bukavu) ; ~7 949 km² transférés du Bas-Zaïre à Kinshasa vers 1980 [SECONDAIRE, Statoids] ; « province » de Kibali-Ituri proclamée en 1999 par une force d'occupation, non reconnue [SECONDAIRE]. Vers 1954-1956 : 26 districts (Léopoldville : Léopoldville, Lac Léopold II, Kwilu, Kwango, Bas-Congo, Cataractes ; Kasaï : Lulua, Sankuru, Kabinda, Kasaï ; Équateur : Équateur, Mongala, Ubangi, Tshuapa ; Orientale : Stanleyville, Ituri, Bas-Uele, Haut-Uele ; Kivu : Sud-Kivu, Nord-Kivu, Maniema ; Katanga : Élisabethville, Tanganika, Lualaba, Haut-Lomami, Luapula-Moero) [SECONDAIRE].

**Filiation 1960 → 1963 → 1966/67** (WorldStatesmen, dates de création au 14/08/1962 sauf mention ; **à recouper avec le Moniteur congolais**) [SECONDAIRE] :

| Province 1960 | Provinces 1962-1963 (« provincettes ») | 1966 (12) | 1967-1988 (8 + Kinshasa) |
|---|---|---|---|
| Léopoldville | Kongo Central ; Kwango ; Kwilu ; Mai-Ndombe (Lac Léopold II) ; Léopoldville (capitale, territoire de la capitale) | Kongo Central ; Bandundu (Kwango + Kwilu + Mai-Ndombe) ; Kinshasa séparée | Bas-Congo (→ Bas-Zaïre 1971) ; Bandundu ; Kinshasa |
| Équateur | Cuvette-Centrale ; Ubangi ; Moyen-Congo (5/02/1963, reste de l'Équateur) | Équateur (réunifié) | Équateur |
| Orientale | Kibali-Ituri (27/07/1962) ; Uele (27/07/1962) ; Haut-Congo (27/03/1963, reste) | Haut-Congo (réunifié le 28/12/1966 selon la source) | Orientale (→ Haut-Zaïre 1971) |
| Kivu | Nord-Kivu ; Maniema ; Kivu-Central (18/05/1963) | Nord-Kivu ; Sud-Kivu (Kivu-Central + Maniema) | Kivu (réunifié le 28/12/1966) |
| Kasaï | Luluabourg ; Unité Kasaïenne ; Sud-Kasaï ; Lomami ; Sankuru | Kasaï-Occidental (Luluabourg + Unité Kasaïenne) ; Kasaï-Oriental (Sud-Kasaï + Lomami + Sankuru) | Kasaï-Occidental ; Kasaï-Oriental |
| Katanga | Nord-Katanga (11/07/1962) ; Lualaba (30/06/1963) ; Katanga-Oriental (8/07/1963) — sécession jusqu'au 14/01/1963 | Nord-Katanga ; Sud-Katanga (22 ou 24/04/1966) | Katanga (→ Shaba 1971/72) |

**Filiation 1988 → 2015** (province mère confirmée par le tableau d'en.wikipedia et par Statoids ; composition en districts **[DÉDUIT]** à partir des districts de la fin de la période coloniale, non vérifiée dans la loi 15/006 qui décrit les limites physiquement) :

| Province 1988-2015 | Provinces 2015 |
|---|---|
| Kinshasa | Kinshasa (inchangée) |
| Bas-Congo | Kongo-Central (renommage, territoire inchangé) |
| Bandundu | Kwango, Kwilu, Mai-Ndombe |
| Équateur | Équateur, Sud-Ubangi, Nord-Ubangi, Mongala, Tshuapa |
| Orientale | Tshopo, Bas-Uele, Haut-Uele, Ituri |
| Nord-Kivu | Nord-Kivu (inchangée) |
| Sud-Kivu | Sud-Kivu (inchangée) |
| Maniema | Maniema (inchangée) |
| Katanga | Haut-Katanga, Lualaba, Haut-Lomami, Tanganyika |
| Kasaï-Oriental | Lomami, Kasaï-Oriental, Sankuru |
| Kasaï-Occidental | Kasaï, Kasaï-Central |

Nota : la phase de Statoids (1 = inchangée, 2 = anciens districts, 3 = nouvelle province dont le chef-lieu était celui d'une ancienne province) explique pourquoi **Équateur, Kasaï-Oriental (2015) ≠ Équateur, Kasaï-Oriental (1988)** malgré des noms et codes ISO identiques.

**Limites historiques numérisées ouvertes** :
- **Aucune couche vectorielle ouverte et sourcée trouvée pour 1933, 1960, 1963 ou 1966** [constat de recherche ; non exhaustif]. Pistes : cartes de Wikimedia Commons (ex. `BelgianCongoProvinces-1933-60.svg`) à géoréférencer ; relations d'[OpenHistoricalMap](https://api.openhistoricalmap.org/relation/2839755/history/2) (non vérifiées) ; *Atlas général du Congo* et MRAC/Tervuren (cartes scannées, licences à vérifier) ; couche FEWS NET 1996 « Zaire admin1 » (geo.nyu.edu, non ouverte ici).
- **FAO GAUL** suit les changements d'unités **depuis 1990 seulement** (une couche par année, codes numériques) ; GAUL 2024 sous CC BY 4.0 — [FAO](https://www.fao.org/agroinformatics/open-data-and-knowledge/data-sets/data-sets-detail/global-gaul-new-2024-release/en), [Wikipédia GAUL](https://en.wikipedia.org/wiki/Global_Administrative_Unit_Layers) [SECONDAIRE] → couvre 1990-2015 (11 provinces) et 2015+.
- [geoBoundaries](https://www.geoboundaries.org/) : licence « gbOpen » compatible CC BY 4.0 / ODbL selon la source, versions numérotées, **pas de couches historiques** annoncées [CONFIRMÉ].
- **Reconstruction possible** [DÉDUIT] : comme les 26 provinces de 2015 sont des démembrements **sans modification des limites externes des anciennes provinces**, les provinces 1988-2015 s'obtiennent par fusion exacte (Bandundu = Kwango ∪ Kwilu ∪ Mai-Ndombe, etc.) ; 1967-1988 en ajoutant Kivu = Nord-Kivu ∪ Sud-Kivu ∪ Maniema ; 1960 : Léopoldville = Kinshasa ∪ Kongo-Central ∪ Bandundu (à l'écart près du transfert vers Kinshasa vers 1980). Les provincettes 1962-1966 et les districts coloniaux ne sont reconstructibles **qu'approximativement**, par affectation de territoires (ou de zones de santé) à chaque unité historique.

### 2.5 Correspondance entre versions territoriales

- **Eurostat NUTS** — [ec.europa.eu/eurostat/web/nuts/history](https://ec.europa.eu/eurostat/web/nuts/history) [CONFIRMÉ] : versions datées (NUTS 2003, 2006, 2010, 2013, 2016, 2021, 2024, 2027) avec périodes d'application ; **stabilité minimale de 3 ans** ; fichiers de changements version→version téléchargeables ; en cas de changement, le pays doit **rétropoler ses séries** sur le nouveau découpage dans les 2 ans. Leçon : le code n'identifie une unité **qu'à l'intérieur d'une version** ; on publie toujours « code + version ».
- **IBGE** : pages IBGE inaccessibles (HTTP 403) [NON VÉRIFIÉ en direct]. Méthode des **Áreas Mínimas Comparáveis (AMC)** documentée par Ehrl (2017) — [SciELO](https://www.scielo.br/j/ee/a/d87GfsmvZGhsjTQPLpb8hBJ/?lang=en) [SECONDAIRE académique] : à partir de la table généalogique officielle *Evolução da divisão territorial do Brasil 1872-2010* (IBGE 2011), on fusionne itérativement les municipalités liées par une scission/fusion pour obtenir des agrégats dont la frontière est **fixe sur toute la période** (482 AMC pour 1872-2010) ; limites : noms non uniques (« municipality codes are unique, their names are not »), appariements manuels, AMC très grandes dans le Nord.
- **Interpolation surfacique** (pondération par la part de surface d'intersection) : simple, mais fausse dans un pays où la population est très concentrée (fleuve, routes, villes) [DÉDUIT, principe standard].
- **Interpolation pondérée par la population** (dasymétrique) avec **WorldPop** : produits *top-down* (100 m ou 1 km, chaque année 2015-2030, contraints aux totaux officiels) et *bottom-up* (enquêtes + modèle, « more accurate outputs than top-down approaches where census data are outdated ») — [worldpop.org/methods/populations](https://www.worldpop.org/methods/populations/) [CONFIRMÉ]. Pour la RDC, estimations *bottom-up* à 100 m (v1.0 → v4.4) pour Kinshasa, Kongo-Central, Kwango, Kwilu, Mai-Ndombe, puis Kasaï (modèle entraîné sur le Kwilu) — [README v4.4](https://data.worldpop.org/repo/wopr/COD/population/v4.4/Province/Kwilu/COD_Kwilu_province_population_v4.4_README.pdf) (vu en extrait de recherche) [SECONDAIRE]. Licence WorldPop non indiquée sur la page de méthode [NON VÉRIFIÉ].
- Le schéma COD-AB lui-même prévoit `valid_from` / `valid_to` et `version` par unité (vérifié dans le XLSX) — mais ces dates sont celles **du jeu de données**, pas de l'existence juridique de l'unité (ex. Kinshasa `valid_from = 2026-11-26`).

### 2.6 Indexation spatiale H3

- Table officielle des résolutions — [h3geo.org/docs/core-library/restable](https://h3geo.org/docs/core-library/restable/) [CONFIRMÉ] ; nombre de cellules pour la RDC calculé avec la surface COD-AB adm0 = 2 329 428 km² [DÉDUIT, calcul] :

| Rés. | Aire moy. (km²) | Arête moy. (km) | Cellules ≈ RDC | Usage proposé |
|---|---|---|---|---|
| 4 | 1 770,35 | 26,07 | ~1 316 | vue nationale, cartes de chaleur |
| 5 | 252,90 | 9,85 | ~9 211 | **agrégats nationaux de proximité** (ordre de grandeur d'une aire de santé rurale) |
| 6 | 36,13 | 3,72 | ~64 475 | **défaut pour population/accès** (rural) |
| 7 | 5,16 | 1,41 | ~451 327 | **villes**, accès aux structures de santé |
| 8 | 0,737 | 0,53 | ~3,16 M | urbain fin (Kinshasa), à limiter aux villes |
| 9 | 0,105 | 0,20 | ~22 M | à éviter en D1 |

- Hiérarchie d'ouverture 7 : « logical containment in the index is exact » mais l'inclusion **géographique** parent/enfants est approximative ; il faut utiliser H3 « as an optimization in addition to a more precise point-in-polygon check » — [h3geo.org/docs/highlights/indexing](https://h3geo.org/docs/highlights/indexing) [CONFIRMÉ]. **Conséquence : ne jamais agréger une statistique officielle d'une province via `cellToParent`** ; l'appartenance cellule → unité se calcule dans l'ETL par jointure spatiale.
- Proximité : `gridDisk(k)` = disque plein des cellules à distance ≤ k (ordre non garanti, cas des pentagones) ; `gridDistance` peut échouer ; chemins non stables entre versions — [h3geo.org/docs/api/traversal](https://h3geo.org/docs/api/traversal) [CONFIRMÉ]. Aucun pentagone H3 n'est situé en RDC [NON VÉRIFIÉ].

### 2.7 Cartographie web

- **PMTiles** (spec **v3**) : archive mono-fichier de tuiles Z/X/Y lue par **requêtes HTTP Range**, déduplication interne, **lecture seule** (toute mise à jour réécrit le fichier) — [docs.protomaps.com/pmtiles](https://docs.protomaps.com/pmtiles/) [CONFIRMÉ].
- **Création** : tippecanoe **≥ 2.17** écrit directement du `.pmtiles` (`tippecanoe -zg --projection=EPSG:4326 -o x.pmtiles -l couche x.json`) ; `tile-join` fusionne ; GDAL ≥ 3.8 a un pilote PMTiles « recommended only for smaller datasets » ; `pmtiles convert` depuis MBTiles ; Planetiler sert aux fonds de carte OSM (profil Protomaps) — [docs.protomaps.com/pmtiles/create](https://docs.protomaps.com/pmtiles/create) [CONFIRMÉ].
- **tippecanoe** (Felt) : limite par défaut **500 Ko compressés par tuile** (`-M`) et 200 000 entités (`-O`) ; pour des polygones continus (provinces) la doc recommande `--coalesce-densest-as-needed --extend-zooms-if-still-dropping` ; `--detect-shared-borders` est **déprécié** au profit de `--no-simplification-of-shared-nodes` (indispensable pour éviter les « trous » entre unités voisines) ; `-y`/`-x` pour garder/retirer des attributs — [github.com/felt/tippecanoe](https://github.com/felt/tippecanoe) [CONFIRMÉ].
- **Service depuis Cloudflare** — [docs.protomaps.com/deploy/cloudflare](https://docs.protomaps.com/deploy/cloudflare) [CONFIRMÉ] : Worker fourni par le dépôt PMTiles, binding R2 `BUCKET`, variables `ALLOWED_ORIGINS`, `PUBLIC_HOSTNAME`, `CACHE_CONTROL` (défaut `public, max-age=86400`), `PMTILES_PATH` ; expose `/{nom}/{z}/{x}/{y}.mvt` et TileJSON ; **le cache ne fonctionne que sur un domaine personnalisé** (pas `workers.dev`) ; R2 « known to have higher latency (500ms or higher) » d'où l'intérêt du cache ; téléversement par l'interface web limité à 300 Mo (au-delà : rclone).
- **API R2 Workers** : `get()` accepte `options.range` (offset/length/suffix), **une seule plage** par requête ; un en-tête multi-plages provoque la lecture complète — [developers.cloudflare.com/r2/api/workers/workers-api-reference](https://developers.cloudflare.com/r2/api/workers/workers-api-reference/) [CONFIRMÉ]. Limites R2 : objet ≤ ~5 TiB, envoi mono-partie ≤ ~5 GiB, **r2.dev réservé au développement** (429 au-delà de quelques centaines de req/s) — [r2/platform/limits](https://developers.cloudflare.com/r2/platform/limits/), [r2/buckets/public-buckets](https://developers.cloudflare.com/r2/buckets/public-buckets/) [CONFIRMÉ]. Support des requêtes Range par un bucket public sur domaine personnalisé : **non documenté sur la page lue** [NON VÉRIFIÉ].
- **MapLibre GL JS** : bibliothèque TypeScript/WebGL de rendu de tuiles vectorielles, **v6 en modules ES uniquement** (`maplibre-gl@^6.23.1` dans les exemples), `addProtocol` documenté — [maplibre.org/maplibre-gl-js/docs](https://maplibre.org/maplibre-gl-js/docs/) [CONFIRMÉ]. Intégration PMTiles : `maplibregl.addProtocol("pmtiles", new Protocol().tile)` puis source `"url": "pmtiles://https://…"` (minzoom/maxzoom déduits) — [docs.protomaps.com/pmtiles/maplibre](https://docs.protomaps.com/pmtiles/maplibre) [CONFIRMÉ].
- **Tailles de fichiers** : les exports COD-AB 2026 complets (5 niveaux, pleine résolution) font **337,6 Mo (SHP zip), 333,5 Mo (GeoJSON zip), 158,2 Mo (GDB zip)** (métadonnées HDX en cache) [CONFIRMÉ]. Taille des PMTiles après simplification : **non mesurée** ; ordre de grandeur attendu de quelques Mo pour provinces + territoires + ZS et quelques dizaines de Mo avec les 9 566 aires de santé [DÉDUIT — à mesurer lors du premier build].
- **Noms multilingues** : le schéma COD-AB a `name1..3`/`lang1..3` (vides pour la RDC) ; Wikidata possède des propriétés d'identifiants (HASC = P8119, format `CD.XX`) [CONFIRMÉ, [wikidata.org/wiki/Property:P8119](https://www.wikidata.org/wiki/Property:P8119)] ; aucune source officielle de toponymes en lingala, swahili, kikongo ou tshiluba n'a été trouvée [NON VÉRIFIÉ]. Le laboratoire de toponymie de l'IGC (UNGEGN) est l'interlocuteur officiel naturel.

### 2.8 Liste vérifiée des 26 provinces

Colonnes : P-code COD-AB 2026 et ancien code (srcid) [CONFIRMÉ, XLSX en cache] ; ISO 3166-2 [SECONDAIRE, [en.wikipedia ISO 3166-2:CD](https://en.wikipedia.org/wiki/ISO_3166-2:CD) — la plateforme OBP de l'ISO n'a pas été consultée] ; HASC [SECONDAIRE, Statoids] ; n° IGC [CONFIRMÉ pour 1-24 et 26, 25 présumé] ; chef-lieu [CONFIRMÉ, loi 15/006] ; surface COD-AB (couche principale, lacs frontaliers exclus) ; province 1988-2015.

| P-code | srcid | ISO 3166-2 | HASC | IGC | Nom (loi 15/006) | Chef-lieu | km² (COD-AB) | Province 1988-2015 |
|---|---|---|---|---|---|---|---|---|
| COD.001 | CD10 | CD-KN | CD.KN | 1 | Ville de Kinshasa | Kinshasa | 10 248 | Kinshasa |
| COD.002 | CD20 | CD-BC | CD.BC | 2 | Kongo Central | Matadi | 54 080 | Bas-Congo |
| COD.003 | CD31 | CD-KG | CD.KG | 3 | Kwango | Kenge | 89 795 | Bandundu |
| COD.004 | CD32 | CD-KL | CD.KU | 4 | Kwilu | **Bandundu** | 79 141 | Bandundu |
| COD.005 | CD33 | CD-MN | CD.MA | 5 | Mai-Ndombe | Inongo | 130 336 | Bandundu |
| COD.006 | CD41 | CD-EQ | CD.ET | 6 | Équateur | Mbandaka | 101 075 | Équateur |
| COD.007 | CD42 | CD-SU | CD.SU | 8 | Sud-Ubangi | Gemena | 51 955 | Équateur |
| COD.008 | CD43 | CD-NU | CD.NU | 7 | Nord-Ubangi | Gbadolite | 54 554 | Équateur |
| COD.009 | CD44 | CD-MO | CD.MO | 9 | Mongala | Lisala | 58 144 | Équateur |
| COD.010 | CD45 | CD-TU | CD.TP | 10 | Tshuapa | Boende | 135 123 | Équateur |
| COD.011 | CD51 | CD-TO | CD.TO | 11 | Tshopo | Kisangani | 195 703 | Orientale |
| COD.012 | CD52 | CD-BU | CD.BU | 12 | Bas-Uele | Buta | 149 231 | Orientale |
| COD.013 | CD53 | CD-HU | CD.HU | 13 | Haut-Uele | Isiro | 89 777 | Orientale |
| COD.014 | CD54 | CD-IT | CD.IT | 14 | Ituri | Bunia | 65 368 | Orientale |
| COD.015 | CD61 | CD-NK | CD.NK | 15 | Nord-Kivu | Goma | 58 703 | Nord-Kivu |
| COD.016 | CD62 | CD-SK | CD.SK | 16 | Sud-Kivu | Bukavu | 64 162 | Sud-Kivu |
| COD.017 | CD63 | CD-MA | CD.MN | 17 | Maniema | Kindu | 129 649 | Maniema |
| COD.018 | CD71 | CD-HK | CD.HK | 18 | Haut-Katanga | Lubumbashi | 125 583 | Katanga |
| COD.019 | CD72 | CD-LU | CD.LB | 20 | Lualaba | Kolwezi | 120 931 | Katanga |
| COD.020 | CD73 | CD-HL | CD.HL | 19 | Haut-Lomami | Kamina | 109 195 | Katanga |
| COD.021 | CD74 | CD-TA | CD.TG | 21 | Tanganyika | Kalemie | 130 769 | Katanga |
| COD.022 | CD81 | CD-LO | CD.LM | 22 | Lomami | Kabinda | 54 174 | Kasaï-Oriental |
| COD.023 | CD82 | CD-KE | CD.KO | 24 | Kasaï Oriental | Mbuji-Mayi | 9 772 | Kasaï-Oriental |
| COD.024 | CD83 | CD-SA | CD.SN | 23 | Sankuru | Lusambo | 107 272 | Kasaï-Oriental |
| COD.025 | CD91 | CD-KC | CD.LL | 26 | Kasaï Central | Kananga | 57 238 | Kasaï-Occidental |
| COD.026 | CD92 | CD-KS | CD.KS | 25 (présumé) | Kasaï | Tshikapa | 97 451 | Kasaï-Occidental |

Points de vigilance tirés de ce tableau :
- **Chefs-lieux** : la loi 15/006 fixe **Bandundu** pour le Kwilu (Statoids indique Kikwit) et **Tshikapa** pour le Kasaï (Statoids : Luebo) ; Statoids note un débat Lusambo/Lodja pour le Sankuru. La loi fait foi.
- **Collisions de codes** : ISO `CD-MA` = Maniema, HASC `CD.MA` = Mai-Ndombe ; ISO `CD-MN` = Mai-Ndombe, HASC `CD.MN` = Maniema. Ordre Sud-/Nord-Ubangi inversé entre P-codes (COD.007 = Sud) et IGC (7 = Nord).
- **Codes ISO réutilisés pour un territoire différent** : `CD-EQ`, `CD-KE`, `CD-BC` (renommé de Bas-Congo, territoire inchangé), `CD-KN`, `CD-MA`, `CD-NK`, `CD-SK` existaient avant le 15/11/2016 ; `CD-EQ` et `CD-KE` désignaient alors les **grandes** provinces de 1988. Supprimés le 15/11/2016 : `CD-BN`, `CD-KA`, `CD-KW`, `CD-OR` ; `CD-HC` → `CD-OR` le 21/05/2002 [SECONDAIRE].
- **Surfaces divergentes** : Kasaï-Oriental 9 772 km² (COD-AB 2026) / 9 545 (en.wikipedia) / 9 481 (fr.wikipedia, Statoids). Somme COD-AB adm0 = 2 329 429 km² (lacs frontaliers exclus) contre 2 345 249 km² (somme Statoids). Toujours publier la surface **avec sa source et sa version**.

---

## 3. Recommandations pour rdcdata.org

### 3.1 Le modèle territorial proposé (livrable clé)

Principes (justifications entre crochets) :
- **P1 — Identifiant interne stable, jamais un code externe.** Chaque unité reçoit un `unite_id` rdcdata immuable (ex. `u:prov:kwilu:2015`). Les P-codes ont changé de format en 2026 et six codes de ZS ont été **réattribués à d'autres zones** (caveats HDX) ; les codes ISO ont été réutilisés pour des territoires différents (2016). Un code externe n'est donc ni stable ni univoque.
- **P2 — Une unité = une extension territoriale.** Si les limites changent substantiellement, c'est une **nouvelle unité** (Équateur 1988 ≠ Équateur 2015), reliée à l'ancienne par un événement et une correspondance. Un simple renommage (Bas-Congo → Kongo-Central) garde la même unité et ajoute un nom daté. [Pratique NUTS : un code ne vaut qu'au sein d'une version.]
- **P3 — Intervalles semi-ouverts `[valid_from, valid_to)`**, `valid_to = NULL` pour l'actuel ; dates ISO 8601 avec précision explicite (`1966`, `1966-04`, `1966-04-25`) et **la source de la date**. Distinguer la date juridique (promulgation) de la date d'installation effective.
- **P4 — Hiérarchies multiples et versionnées** : `ADM` (légale), `SANTE` (ZS/AS), `HIST` (districts coloniaux, provincettes), plus tard `ELECT` (CENI), `INS` (zones de dénombrement du futur recensement).
- **P5 — Les observations pointent vers `unite_id`**, jamais vers un P-code ; la donnée est stockée **dans la géographie de publication d'origine** ; toute série harmonisée est une **série dérivée** portant la méthode et la table de passage utilisées.

Schéma (SQLite/D1 ; à placer dans une base D1 **`territoire`** dédiée, référentiel commun à toutes les bases thématiques) :

```sql
-- Versions de découpage (une ligne = un état cohérent d'une hiérarchie)
CREATE TABLE decoupage_version (
  id            TEXT PRIMARY KEY,   -- 'adm-2015', 'adm-1988', 'rc-1963', 'sante-grid3-v8', 'codab-2026-v01'
  hierarchie    TEXT NOT NULL,      -- 'ADM' | 'SANTE' | 'HIST' | 'ELECT' | 'INS'
  libelle_fr    TEXT NOT NULL,
  valid_from    TEXT NOT NULL,
  valid_to      TEXT,
  texte_juridique TEXT,             -- 'Loi organique 15/006 du 25/03/2015'
  source_url    TEXT,
  fiabilite     TEXT NOT NULL       -- 'officiel' | 'operationnel' | 'secondaire' | 'reconstruit'
);

-- Unités territoriales (identifiant interne stable)
CREATE TABLE unite (
  id            TEXT PRIMARY KEY,   -- 'u:prov:kwilu:2015'
  type          TEXT NOT NULL,      -- pays|province|ville_province|district|territoire|ville|commune|secteur|chefferie|
                                    -- groupement|quartier|zone_sante|aire_sante|provincette|region|sous_region|district_colonial|vice_gouvernement
  nom_officiel  TEXT NOT NULL,
  valid_from    TEXT,               -- existence juridique / effective
  valid_to      TEXT,
  date_precision TEXT,              -- 'jour'|'mois'|'annee'
  statut        TEXT NOT NULL,      -- 'officiel'|'operationnel'|'de_facto'|'non_reconnu'|'reconstruit'
  chef_lieu_id  TEXT,               -- lien vers une unité (ville) ou un lieu
  surface_km2   REAL, surface_source TEXT,
  geom_cle_r2   TEXT,               -- clé R2 de la géométrie (FlatGeobuf/GeoJSON) ; NULL si pas de géométrie
  geom_qualite  TEXT,               -- 'legale_numerisee'|'derivee_sante'|'reconstruite_agregation'|'approximative'
  note          TEXT
);

-- Appartenance d'une unité à une version et à un parent (hiérarchies multiples)
CREATE TABLE unite_appartenance (
  unite_id      TEXT NOT NULL REFERENCES unite(id),
  version_id    TEXT NOT NULL REFERENCES decoupage_version(id),
  parent_id     TEXT REFERENCES unite(id),
  niveau        INTEGER NOT NULL,   -- niveau dans CETTE hiérarchie (COD-AB : 3 = zone de santé)
  PRIMARY KEY (unite_id, version_id)
);

-- Codes externes multiples et datés
CREATE TABLE unite_code (
  unite_id      TEXT NOT NULL REFERENCES unite(id),
  systeme       TEXT NOT NULL,      -- 'pcode_codab_2026'|'pcode_v01'(=srcid)|'iso3166_2'|'hasc'|'fips'|'igc_interieur'|
                                    -- 'gaul'|'geoboundaries'|'dhis2_uid'|'ins'|'wikidata'|'osm_relation'|'grid3'
  code          TEXT NOT NULL,
  valid_from    TEXT, valid_to TEXT,
  source_dataset TEXT,              -- id du dataset d'origine (table datasets)
  PRIMARY KEY (systeme, code, unite_id, valid_from)  -- un code peut désigner plusieurs unités dans le temps (ISO CD-EQ)
);
CREATE INDEX unite_code_lookup ON unite_code(systeme, code);

-- Noms multilingues et historiques
CREATE TABLE unite_nom (
  unite_id      TEXT NOT NULL REFERENCES unite(id),
  langue        TEXT NOT NULL,      -- BCP 47 : 'fr','ln','sw','kg','lua','en'
  nom           TEXT NOT NULL,
  type_nom      TEXT NOT NULL,      -- 'officiel'|'ancien'|'variante'|'exonyme'|'graphie_source'
  valid_from    TEXT, valid_to TEXT,
  source        TEXT, valide_par TEXT
);

-- Événements territoriaux (généalogie, cf. table généalogique IBGE)
CREATE TABLE evenement (
  id            TEXT PRIMARY KEY,
  date_evt      TEXT NOT NULL, date_precision TEXT,
  type          TEXT NOT NULL,      -- creation|suppression|scission|fusion|transfert_partiel|renommage|
                                    -- changement_code|changement_chef_lieu|rectification_limite|changement_statut
  texte_juridique TEXT, source_url TEXT, fiabilite TEXT
);
CREATE TABLE evenement_lien (
  evenement_id  TEXT NOT NULL REFERENCES evenement(id),
  unite_avant   TEXT REFERENCES unite(id),
  unite_apres   TEXT REFERENCES unite(id)
);

-- Tables de correspondance pondérées entre unités de versions différentes
CREATE TABLE correspondance (
  de_unite      TEXT NOT NULL REFERENCES unite(id),
  vers_unite    TEXT NOT NULL REFERENCES unite(id),
  methode       TEXT NOT NULL,      -- 'identite'|'inclusion'|'surface'|'population'|'expert'
  poids         REAL NOT NULL,      -- part de 'de_unite' affectée à 'vers_unite' (somme = 1 par de_unite et méthode)
  annee_ponderation INTEGER,        -- ex. 2020 pour WorldPop 2020
  source_ponderation TEXT,          -- 'worldpop-topdown-2020-100m' ...
  PRIMARY KEY (de_unite, vers_unite, methode, annee_ponderation)
);

-- Pavage H3 des unités (calculé dans l'ETL, jamais via cellToParent)
CREATE TABLE unite_h3 (
  unite_id      TEXT NOT NULL REFERENCES unite(id),
  resolution    INTEGER NOT NULL,   -- 5, 6 ou 7
  cellule       TEXT NOT NULL,      -- index H3 hexadécimal
  part_surface  REAL, part_population REAL,
  PRIMARY KEY (resolution, cellule, unite_id)
) WITHOUT ROWID;
```

Évolution du schéma existant (`migrations/0001_init.sql`) : `areas(pcode, legacy_pcode)` → remplacer la clé `pcode` par `unite_id` dans `observations`, déplacer `pcode`/`legacy_pcode` dans `unite_code` ; ajouter à `observations` (ou au dataset) la `version_id` de la géographie de publication. Comme D1 est découpé en une base par thème, **dupliquer en lecture seule la table `unite` minimale** (id, type, nom, parent) dans chaque base thématique lors du chargement, ou faire la jointure dans le Worker [DÉDUIT ; l'absence de jointure inter-bases D1 est à confirmer par la mission Cloudflare].

### 3.2 Recommandations numérotées

1. **Adopter le modèle §3.1** et charger d'abord `adm-2015` (26 provinces, 165 adm2 COD-AB) + `sante-codab-2026` (519 ZS, 9 566 AS) depuis le XLSX COD-AB déjà en cache, en conservant **`pcode`, `srcid`, `version`, `updated`, `valid_from`** dans `unite_code`. [Justification : schéma COD-AB vérifié ; caveats de réattribution de codes.]
2. **Typer correctement les niveaux COD-AB** : ne jamais nommer adm3 « secteur/chefferie » ; l'étiqueter « zone de santé (hiérarchie sanitaire) » ; marquer les adm2 COD-AB `geom_qualite = 'derivee_sante'`. [Notes HDX : « dissolved from the health areas ».]
3. **Construire la table `pcode_v01 → pcode_2026`** et **une table de re-liaison spéciale pour les 6 ZS réattribuées** (CD320403, CD320404, CD320405, CD720303, CD730501, CD730604) et les déplacements listés ; toute donnée sanitaire codée en v01 doit passer par cette table, avec contrôle par nom + géométrie. [Caveats HDX.]
4. **Créer la version `adm-1988` (11 provinces) par fusion exacte** des 26 provinces (§2.4) et `adm-1967` (Kivu réunifié), avec `geom_qualite = 'reconstruite_agregation'` ; c'est indispensable pour publier les séries 1984-2015 (recensement 1984, enquêtes MICS/EDS antérieures à 2015). [Loi 15/006 : démembrement ; tableau de filiation.]
5. **Pour 1960 et 1962-1966, procéder « à la IBGE »** : affecter chaque territoire actuel (ou chaque ZS) à une unité historique dans une table `correspondance` de méthode `expert`, sourcée ligne par ligne ; publier ces géométries comme **« référence historique, limites approximatives »**. Ne pas promettre de précision coloniale (districts 1888-1933) : limiter l'affichage à des cartes indicatives. [Absence de couches ouvertes constatée ; méthode AMC.]
6. **Saisir la chronologie §2.4 dans `evenement`** avec le niveau de fiabilité et la source ; **prioriser la vérification des dates divergentes** (6 ou 25/04/1966 ; 12/1966 vs 27/04/1967 ; 1933 vs 1935) dans le *Moniteur congolais* / Journal officiel avant publication. [Divergences constatées.]
7. **Harmonisation des séries** : publier par défaut la géographie d'origine ; proposer en option une série « harmonisée 2015 » calculée par **pondération population WorldPop** (top-down 100 m, année la plus proche) et, à défaut, par surface ; afficher la méthode dans l'interface et l'API. [WorldPop : estimations contraintes aux totaux officiels ; principe NUTS de rétropolation.]
8. **Codes publics** : exposer dans l'API `unite_id` + tous les codes (P-code 2026, ancien P-code, ISO, HASC, IGC) avec leurs dates ; **ne jamais résoudre un code sans le système** (`?code=CD-MA&systeme=iso3166_2`) à cause des collisions ISO/HASC. [§2.8.]
9. **Intégrer les codes officiels du ministère de l'Intérieur/IGC** (secteurs/chefferies) comme système `igc_interieur`, après nettoyage des doublons (ex. Moanda), et contacter l'IGC (laboratoire de toponymie) pour la nomenclature officielle et les toponymes. [Documents UNGEGN 2021.]
10. **H3** : calculer dans l'ETL (Python `h3`) le pavage des unités aux résolutions **5, 6, 7** (≈ 9 k, 64 k, 451 k lignes, compatibles D1) avec parts de surface et de population ; réserver la rés. 8 aux villes ; utiliser `gridDisk` pour la proximité (ex. structures de santé à ≤ k anneaux) et toujours confirmer par point-dans-polygone pour les attributions exactes. [Doc H3.]
11. **Tuiles** : un fichier PMTiles **par version de découpage** (`tuiles/adm-2015/codab-2026-v01.pmtiles`, `tuiles/adm-1988/…`, `tuiles/hist-1963/…`), couches `provinces`, `territoires`, `zones_sante`, `aires_sante`, généré par tippecanoe ≥ 2.17 avec `--no-simplification-of-shared-nodes --coalesce-densest-as-needed --extend-zooms-if-still-dropping`, **attributs réduits à `unite_id` et `nom`** (`-y`) ; les valeurs statistiques viennent de l'API (jointure côté client). Noms de fichiers **immuables et versionnés** (le format est en lecture seule ; cela permet un cache long). [Docs Protomaps, tippecanoe.]
12. **Service** : Worker PMTiles Protomaps + binding R2, **sur un domaine personnalisé** (ex. `tuiles.rdcdata.org`) pour bénéficier du cache ; `ALLOWED_ORIGINS` limité à `rdcdata.org` ; `CACHE_CONTROL` long (fichiers versionnés). Ne pas utiliser `r2.dev` en production. [Docs Protomaps/Cloudflare R2.]
13. **Fond de carte** : extrait RDC du fond Protomaps (OSM) en PMTiles, hébergé sur le même R2 [DÉDUIT — commande `pmtiles extract` à vérifier dans la doc CLI].
14. **Noms multilingues** : table `unite_nom` ; ne traduire que les génériques (« Province de… », « Territoire de… ») et les exonymes attestés ; chaque nom ln/sw/kg/lua doit avoir une **source et un validateur humain** ; garder les noms coloniaux comme `type_nom = 'ancien'` daté (Léopoldville, Stanleyville…).
15. **Documenter chaque géométrie** (source, licence, version, `geom_qualite`) et **citer CIESIN/Columbia, MSPHP, GRID3** pour toute géométrie dérivée de la COD-AB 2026. [Caveats HDX.]

---

## 4. Risques et points d'attention

- **Instabilité des codes** : changement de format des P-codes (2026), réattribution de 6 codes de ZS, réutilisation des codes ISO en 2016, collisions ISO/HASC. Toute jointure par code sans système ni date produira des erreurs silencieuses.
- **Limites non officielles** : la COD-AB 2026 dérive les territoires des aires de santé ; les limites légales (loi 15/006) ne sont que littérales. Ne pas présenter les tracés comme « limites officielles » ; mention obligatoire « limites indicatives » (sensibilité politique : conflits de limites entre provinces et chefferies).
- **Aires de santé changeantes et incomplètes** (Kongo-Central incomplet selon GRID3 v8.0) : ne pas publier d'indicateurs à l'aire de santé sans avertissement.
- **Écart de contour national** (~22 570 km² de lacs exclus) : les surfaces et densités changent selon la couche (`principale` ou `_em`). Choisir une couche et la documenter.
- **Incohérences de métadonnées HDX** (notes vs données, licence CC BY-IGO vs CC BY 4.0, onglet des chefs-lieux en `v02` avec anciens codes) : à signaler à OCHA RDC ; ne pas s'appuyer sur `adm2_type` (vide).
- **Histoire** : dates divergentes entre sources secondaires ; provincettes et districts coloniaux non numérisés ; risque de présenter une reconstruction comme un fait. Étiquette « référence historique — limites reconstruites » obligatoire, séparée des indicateurs actuels (règle du projet).
- **Sensibilité ethnique** : les chefferies sont des entités coutumières ; toute carte au niveau chefferie/groupement doit rester patrimoniale/géographique, jamais associée à des décomptes politiques (règle du projet).
- **Volume D1** : H3 rés. 8 (~3,2 M lignes par unité-niveau) et rés. 9 (~22 M) surchargeraient inutilement une base de 10 Go ; s'en tenir à 5-7.
- **Latence R2** (≥ 500 ms selon Protomaps) : sans domaine personnalisé et cache, la carte sera lente.
- **Licences** : WorldPop (non vérifiée sur la page lue), geoBoundaries (licence par source), cartes historiques (droits des éditeurs) — à vérifier avant toute redistribution.

---

## 5. Questions ouvertes

1. Quelle date `valid_from` retenir pour `adm-2015` : promulgation de la loi 15/006 (25/03/2015), date d'installation effective (juin-juillet 2015, à confirmer au JO), ou les deux (juridique / effective) ? Proposition : stocker les deux, utiliser la date effective pour l'affectation des données.
2. L'INS RDC utilise-t-il une **codification géographique propre** (enquêtes 1-2-3, annuaires, préparation du 2e recensement général) ? Aucune trouvée : à demander à l'INS.
3. Identifiants **DHIS2/SNIS** des ZS et AS : disponibles publiquement ? Lien avec les codes GRID3 ? (RGC annonce PCODE + DHIS2, non vérifié.)
4. Faut-il intégrer les **circonscriptions électorales CENI** (hiérarchie `ELECT`) dès maintenant ?
5. Source géométrique pour **secteurs/chefferies/groupements** : OSM (admin_level 7-8 selon le wiki OSM RDC), RGC, IGC ? Aucune source officielle ouverte confirmée.
6. Validation des dates 1962-1967 dans le *Moniteur congolais* et liste exacte des 12 provinces d'avril 1966.
7. Le n° IGC 25 correspond-il bien au Kasaï ? (Non visible dans l'extrait lu.)
8. Le bucket public R2 sur domaine personnalisé honore-t-il les requêtes Range sans Worker (lecture directe `pmtiles://` depuis le navigateur) ? À tester en local/préproduction, sans action en production.
9. Choix de la couche nationale : contour GRID3 (lacs exclus) ou `_em` (contour v01 avec lacs) pour les surfaces officielles publiées.
10. Toponymie en lingala, swahili, kikongo, tshiluba : quelle instance valide (IGC, universités, traducteurs du projet) ?

---

## 6. Sources

| URL | Statut |
|---|---|
| Cache local : `data/cache/data.humdata.org/236fbd93dc2a62a9-package_show.json` (= https://data.humdata.org/api/3/action/package_show?id=cod-ab-cod) | lue (cache, aucune nouvelle requête) |
| Cache local : `data/cache/data.humdata.org/7975fd04655eb365-cod_admin_boundaries.xlsx` | lue (cache) |
| Cache local : `data/cache/data.humdata.org/a256f1edfadf8ce0-package_show.json` (= package_show?id=cod-ps-cod) | lue (cache) |
| https://data.humdata.org/dataset/cod-ab-global | inaccessible (HTTP 403) |
| https://www.droitcongolais.info/EN/files/128.03.15-Loi-du-25-mars-2015_Limites-de-province.pdf | lue (texte intégral extrait) |
| https://www.droitcongolais.info/EN/files/128.10.08-Loi-du-7-octobre-2008_Entites-territoriale-decentralisees.pdf | lue (art. 4, 5, 123) |
| https://mjp.univ-perp.fr/constit/cd2006.htm | lue (partiellement : art. 2-4 ; art. 226 non atteint) |
| https://www.leganet.cd/Legislation/JO/2015/Numeros/JOS.28.03.2015.pdf | non ouverte (citée par recherche) |
| https://unstats.un.org/unsd/ungegn/sessions/2nd_session_2021/documents/GEGN.2_2021_CRP103_4b_attachment_Tableau_Recapitulatif.pdf | lue |
| https://unstats.un.org/unsd/ungegn/sessions/2nd_session_2021/documents/GEGN.2_2021_CRP103_4b_attachment_CODES_%20DES_ENTITES.pdf | lue (extraits) |
| https://rgc.cd | non lue (résultats de recherche seulement) |
| https://www.statoids.com/ucd.html | lue |
| https://en.wikipedia.org/wiki/ISO_3166-2:CD | lue |
| https://en.wikipedia.org/wiki/Provinces_of_the_Democratic_Republic_of_the_Congo | lue (100 000 premiers caractères) |
| https://fr.wikipedia.org/wiki/Provinces_de_la_r%C3%A9publique_d%C3%A9mocratique_du_Congo | lue |
| https://en.wikipedia.org/wiki/Districts_of_the_Congo_Free_State | lue |
| https://en.wikipedia.org/wiki/Districts_of_the_Belgian_Congo | lue |
| https://en.wikipedia.org/wiki/Provinces_of_the_Belgian_Congo | inaccessible (404) |
| https://worldstatesmen.org/Congo-K_Provinces_1960-1966.html | lue (100 000 premiers caractères) |
| https://academiccommons.columbia.edu/doi/10.7916/hb9r-8p34 | inaccessible (anti-robot) ; extraits de recherche seulement |
| https://geo.btaa.org/catalog/a67ff938-2945-4519-a822-b26736b60495 | inaccessible (vérification navigateur) |
| https://knowledge.base.unocha.org/wiki/pages/tinyurl.action?urlIdentifier=TAD6uQ | inaccessible (page introuvable) |
| https://grid3.org/resources/drc-health-zones | inaccessible (404) |
| https://h3geo.org/docs/core-library/restable/ | lue |
| https://h3geo.org/docs/highlights/indexing | lue |
| https://h3geo.org/docs/api/traversal | lue |
| https://docs.protomaps.com/pmtiles/ | lue |
| https://docs.protomaps.com/pmtiles/create | lue |
| https://docs.protomaps.com/pmtiles/maplibre | lue |
| https://docs.protomaps.com/deploy/cloudflare | lue |
| https://github.com/felt/tippecanoe | lue |
| https://maplibre.org/maplibre-gl-js/docs/ | lue |
| https://developers.cloudflare.com/r2/api/workers/workers-api-reference/ | lue |
| https://developers.cloudflare.com/r2/platform/limits/ | lue |
| https://developers.cloudflare.com/r2/buckets/public-buckets/ | lue |
| https://ec.europa.eu/eurostat/web/nuts/history | lue |
| https://www.ibge.gov.br/geociencias/organizacao-do-territorio/estrutura-territorial/15761-areas-dos-municipios.html | inaccessible (HTTP 403) |
| https://www.ibge.gov.br/geociencias/organizacao-do-territorio/estrutura-territorial/23701-divisao-territorial-brasileira.html | inaccessible (HTTP 403) |
| https://www.scielo.br/j/ee/a/d87GfsmvZGhsjTQPLpb8hBJ/?lang=en | lue |
| https://www.worldpop.org/methods/populations/ | lue |
| https://data.worldpop.org/repo/wopr/COD/population/v4.4/Province/Kwilu/COD_Kwilu_province_population_v4.4_README.pdf | non ouverte (extraits de recherche) |
| https://www.geoboundaries.org/ | lue |
| https://www.fao.org/agroinformatics/open-data-and-knowledge/data-sets/data-sets-detail/global-gaul-new-2024-release/en | non ouverte (extraits de recherche) |
| https://en.wikipedia.org/wiki/Global_Administrative_Unit_Layers | non ouverte (extraits de recherche) |
| https://www.wikidata.org/wiki/Property:P8119 | lue |
| https://leap.unep.org/en/countries/cd/national-legislation/decret-ndeg15005-du-13-avril-2015-determinant-lorganisation-et-le | non ouverte (extraits de recherche) |
| https://www.memoireonline.com/09/19/11052/m_Problematique-de-l-application-de-la-loi-de-programmation-de-26-provinces-en-RDC-Cas-de-la-provinc16.html | non ouverte (extraits de recherche) |
| https://api.openhistoricalmap.org/relation/2839755/history/2 | non ouverte (citée par recherche) |
