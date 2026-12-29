# 08 — Écosystème, positionnement, partenariats et pérennité

> Mission 08 de l'état des lieux de rdcdata.org. Rédigé le 2026-12-28.
> Objectif fixé par le porteur du projet : faire de rdcdata.org **la référence centralisée des données sur le Congo**.
>
> Convention (la même que dans les rapports 01 à 06) :
> - **[confirmé]** : vérifié dans la page ou le fichier officiel cité, lu pendant cette mission ;
> - **[mesuré]** : valeur calculée pendant cette mission à partir d'un fichier officiel ;
> - **[secondaire]** : vu seulement dans une source secondaire (presse, extrait de moteur de recherche, page non officielle) ;
> - **[déduit]** : inférence de l'auteur, non vérifiée.
>
> Limites de la mission : les sites de l'INS (ins-rdc.org : 403 ; ins.cd : domaine introuvable), HDX (403) et
> data.worldbank.org (403) ont refusé l'accès automatisé. Les pages ODIN sont rendues en JavaScript et ont été lues
> vides. Les faits qui en dépendent sont marqués [secondaire]. Ce document n'est ni un avis juridique ni un avis fiscal.

---

## 1. Résumé

1. **Le système statistique de la RDC est l'un des plus faibles d'Afrique en matière d'ouverture.** Score SPI de la Banque mondiale en 2024 : **46,3 sur 100**, contre 73,4 au Kenya et 81,3 en Afrique du Sud. Sur l'ouverture, seulement **8 % de lisibilité par machine** et **8 % de conditions d'utilisation claires**. Score ODIN : **37 sur 100**, 165e rang **[mesuré / secondaire]**.
2. **Aucun acteur ne joue aujourd'hui le rôle de référence centralisée.** L'INS publie surtout des PDF. HDX est humanitaire et fragmenté. La BAD, la Banque mondiale, ACLED, DHS et MICS ne couvrent chacun qu'un domaine. La société civile (Ebuteli, GEC, Congo Check) produit des analyses, pas un entrepôt de données.
3. **Plusieurs lacunes sont durables** : séries provinciales harmonisées (11 puis 26 provinces), données lisibles par machine sous licence claire, séries historiques, langues nationales, API et DOI, et un catalogue qui dise « où se trouve quelle donnée ».
4. **Positionnement recommandé** : rdcdata.org ne produit pas de statistiques officielles. Il **agrège, harmonise, documente, cite et redistribue**. C'est le **complément ouvert de l'INS**, pas son concurrent, avec une méthode publique et un lien systématique vers la source primaire.
5. Le contexte change. La **nouvelle loi statistique** (ordonnance-loi n° 26/015, 2026) fait de l'INS l'« Autorité statistique principale » et crée un « visa statistique ». Le **RGPH-2** est en préparation. Une **convention avec l'INS** est donc stratégique dès 2027.
6. **Ce qui fait une référence**, d'après Our World in Data, Wazimap et StatsBank Ghana : exhaustivité, régularité, citations faciles (DOI, URL permanentes), API, licences claires, graphiques intégrables, présence dans les médias, et surtout **une structure juridique et un financement pluriannuel**. Le portail ouvert du Kenya (KODI) s'est éteint faute de cadre juridique et d'institution hôte.
7. **Pérennité** : une entité juridique est nécessaire dès 2027. Option 1 : une ASBL en RDC (loi 004/2001). Option 2 : une ASBL ou association à l'étranger avec une antenne en RDC. Il faut aussi un financement de base sur plusieurs années (fondations, Banque mondiale, bailleurs bilatéraux) et des coûts d'infrastructure maintenus très bas (environ 5 $/mois sur Cloudflare au MVP).
8. **Principaux risques** : politique (statistiques sensibles, élections, conflits), dépendance à un bailleur, sécurité des contributeurs (incident du Kivu Security Tracker en 2023) et confusion avec la statistique officielle. Les garde-fous sont listés en §3(d).

---

## 2. Constats détaillés

### 2.1 Évaluations du système statistique de la RDC

#### 2.1.1 Statistical Performance Indicators (SPI) — Banque mondiale

Source : fichier officiel `SPI_index.csv` du dépôt GitHub de la Banque mondiale
(https://raw.githubusercontent.com/worldbank/SPI/master/03_output_data/SPI_index.csv). Une seule requête a été faite, car l'API `api.worldbank.org` n'a pas répondu et data.worldbank.org renvoyait 403. Valeurs **[mesuré]**, arrondies à une décimale. Les piliers sont définis dans https://www.worldbank.org/en/programs/statistical-performance-indicators/about-spi : P1 utilisation des données, P2 services de données, P3 produits de données, P4 sources de données, P5 infrastructure de données. Le score global est la moyenne des 5 piliers **[secondaire, extrait de la page « about-spi »]**.

| Pays (2024) | SPI global | P1 utilisation | P2 services | P3 produits | P4 sources | P5 infrastructure |
|---|---|---|---|---|---|---|
| **RDC** | **46,3** | 40 | 62,8 | 64,3 | **24,3** | 40 |
| Kenya | 73,4 | 90 | 70,6 | 80,9 | 45,3 | 80 |
| Nigeria | 69,1 | 100 | 71,0 | 74,9 | 39,8 | 60 |
| Afrique du Sud | 81,3 | 80 | 84,6 | 80,6 | 71,3 | 90 |
| Rwanda | 72,6 | 90 | 72,1 | 74,6 | 56,3 | 70 |
| Ghana | 65,7 | 70 | 66,7 | 80,2 | 56,8 | 55 |
| Cameroun | 66,0 | 70 | 75 | 75,4 | 39,8 | 70 |
| Congo (Brazzaville) | 38,9 | 30 | 29,2 | 61,3 | 23,8 | 50 |

Évolution pour la RDC **[mesuré]** : 45,3 en 2022, 46,8 en 2023, 46,3 en 2024, donc une **stagnation**. Le niveau mondial est de 70,7 en 2024 **[secondaire, communiqué SPI de novembre 2025 cité par la recherche]**.

Détail des sous-dimensions de la RDC en 2024 **[mesuré]**. L'interprétation des codes de colonnes est **[déduit]** de leurs noms ; elle reste à confirmer dans le dictionnaire SPI.

- **Ouverture des données (D2.2) : 0,384.**
  - Lisible par machine : **0,081**.
  - Conditions d'utilisation (licence) : **0,081**.
  - Formats non propriétaires : 0,9.
  - Options de téléchargement : 0,41.
  - Métadonnées disponibles : 0,45.

  Ces éléments viennent de l'évaluation ODIN (voir §2.1.2). **C'est exactement le vide que rdcdata peut combler** : des données lisibles par machine, sous une licence explicite.
- **Recensement de population (D4.1.1) : 0**, car aucun recensement dans la période de référence. Le dernier date de 1984.
- **État civil (D4.2.3 CRVS) : 0.**
- **Données géospatiales au 1er niveau administratif (D4.3) : 0,24.**
- **Année de base des comptes nationaux (D5.2.2) : 0. Année de base de l'IPC (D5.2.4) : 0.**
- **Catalogue de microdonnées NADA (D2.4) : 1.** Selon le SPI, un catalogue NADA existerait donc, mais **cette mission ne l'a pas trouvé** (voir les questions ouvertes).

#### 2.1.2 Open Data Inventory (ODIN) — Open Data Watch

- **ODIN 2024/25** (rapport publié en avril 2025, 197 pays) : la RDC obtient **37** au total, 36 en couverture et 38 en ouverture, au **165e rang** **[secondaire : extrait de la page https://odin.opendatawatch.com/rankings via moteur de recherche ; la page lue directement était vide (rendu JavaScript)]**. Le chiffre de 38 en ouverture **concorde** avec le 0,384 du SPI, ce qui le corrobore **[mesuré + déduit]**.
- **ODIN 2022** : 33 au total, 28 en couverture, 37 en ouverture, au 165e rang **[secondaire, extrait de https://odin.opendatawatch.com/Report/countryProfileUpdated/COD?year=2022]**.
- **Contexte africain dans ODIN 2024/25** **[secondaire]** :
  - Maroc 77,3, Burkina Faso 76,8, Sénégal 75,3 (https://launchbaseafrica.com/2025/08/14/where-is-the-best-official-data-in-africa-the-answer-has-changed/, lue) ;
  - Ghana : de 39 à 54, du 143e au 107e rang ;
  - 10 pays africains au-dessus de 60, contre 2 en 2020.

  **Enseignement** : un score ODIN progresse vite quand on met en ligne des tables lisibles par machine sous licence. Le Ghana l'a fait avec StatsBank, en PX-Web **[déduit à partir de la chronologie]**.
- Le financement d'ODIN vient notamment de **Hewlett** : 1 000 000 $ de soutien général à Open Data Watch en août 2023, sur 36 mois. La **Fondation Gates** a aussi accordé une subvention à Open Data Watch en 2026, pour les « systèmes de données au service de la croissance » en Afrique **[secondaire, extraits des bases de subventions hewlett.org et gatesfoundation.org]**.

#### 2.1.3 Stratégie nationale de développement de la statistique (SNDS) et cadre institutionnel

- **SNDS-1 (2013-2017)**, adoptée en septembre 2012 **[secondaire, extraits de recherche ; documents non ouverts]**. Aucune SNDS ultérieure adoptée n'a été trouvée.
- Le **rapport annuel 2025 de suivi des assignations du ministère du Plan** (https://plan.gouv.cd/wp-content/uploads/2026/07/Rapport-annuel.pdf) mentionne l'action « accélérer les travaux d'actualisation de la stratégie nationale du développement des statistiques » **[secondaire : extrait de recherche, PDF non lu en entier]**. **Conclusion : en décembre 2026, la RDC n'a apparemment pas de SNDS en vigueur** **[déduit]**.
- **Attention aux homonymes** : les SNDS 2022-2026 trouvées sur afristat.org et ins-congo.cg concernent la **République du Congo (Brazzaville)**, pas la RDC.
- **PARIS21** : la RDC ne figure pas parmi les 12 pays partenaires nommés dans un document des réunions du conseil de PARIS21 de novembre 2025 (https://capacity.desa.un.org/node/5361) **[secondaire ; liste partielle]**.
- **Loi statistique 2026** (détails dans le rapport 06, §2.1.4) : l'ordonnance-loi n° 26/015 fait de l'INS l'« Autorité statistique principale ». Elle crée un **visa statistique** et un **Conseil national** présidé par le Premier ministre. **Le texte intégral n'a pas été trouvé.**
- **Appui passé de la Banque mondiale** (https://blogs.worldbank.org/en/opendata/better-data-development-solutions-capacity-building-democratic-republic-congo, lue, 26/02/2020) **[confirmé]** :
  - environ 12 M$ via la Statistics for Results Facility ;
  - un immeuble de 6 étages pour l'INS ;
  - 284 agents formés à SPSS, Stata et R ;
  - 23 diplômes financés ;
  - un **site web** « aligné sur les bonnes pratiques d'archivage et de diffusion ».

  Faiblesses relevées par la Banque : gouvernance du système statistique national incomplète, capacités humaines insuffisantes. Le blog précise que la SRF a pris fin.
- **Stratégie nationale de gouvernance des données (SNGD)** :
  - élaborée avec l'appui de la CEA-ONU ;
  - atelier de validation prévu le 13/11/2025 ;
  - feuille de route avec une « phase 2 : déploiement technique et interopérabilité » en 2028.

  Sources : https://www.uneca.org/eca-events/sites/default/files/resources/documents/TICID/drc-capacity-building-workshops-data-governance/agenda_13_novembre_2025.pdf ; https://www.uneca.org/eca-events/stories/eca-officially-hands-over-national-data-governance-strategy-government-drc **[secondaire]**. Son adoption formelle et l'existence d'un portail national de données ouvertes **ne sont pas confirmées**.
- **RGPH-2** (deuxième recensement général) **[secondaire, presse]** :
  - piloté par l'INS et le Bureau central du recensement, avec l'appui de l'UNFPA ;
  - cartographie censitaire en cours à Kinshasa fin septembre 2026 ;
  - premiers usages de la cartographie évoqués en novembre 2026 ;
  - la BAD annonce un soutien prioritaire.

  Sources : https://fr.allafrica.com/stories/202609260093.html ; https://fr.allafrica.com/stories/202611040466.html ; https://fr.allafrica.com/stories/202604030652.html.

### 2.2 Paysage existant : qui publie quoi sur la RDC

Légende pour la colonne « Qualité » : appréciation de l'auteur **[déduit]**, sauf mention contraire.

#### 2.2.1 Producteurs officiels nationaux

| Acteur | Ce qu'il couvre | Mode de diffusion | Qualité / limites | Ce qu'il ne fait pas |
|---|---|---|---|---|
| **INS RDC**. Site **ins-rdc.org** (cité dans le rapport EDS 2023-24, https://dhsprogram.com/pubs/pdf/PR156/PR156.pdf) ; courriel ins@ins.cd | Annuaires statistiques (édition 2020 couvrant 2015-2019, appui BAD : https://www.undp.org/fr/node/222216) ; ECVM 2024 avec le PNUD (https://www.undp.org/sites/g/files/zskgke326/files/2026-02/undp-cd-rapport_final_ecvm_rdc_2024_1.pdf) ; RGE (recensement des entreprises) ; EDS et MICS en partenariat | **PDF**. Site **inaccessible pendant la mission** (403) | SPI 2024 : 8 % de lisibilité par machine, 8 % de licence claire **[mesuré]**. Annuaires publiés avec plusieurs années de retard **[déduit des millésimes]** | Pas d'API ni de séries longues harmonisées ; licence non trouvée ; pas de calendrier de diffusion trouvé |
| **Ministère du Plan** (plan.gouv.cd) | Rapports de suivi, QUIBB (https://plan.gouv.cd/wp-content/uploads/2024/11/QUIBB-RDC_0.pdf) | PDF | Documents administratifs | Pas de données structurées |
| **Banque centrale du Congo** (bcc.cd) | Monnaie, prix, change, comptes extérieurs | Rapports et bulletins (catalogues historiques trouvés, site non vérifié) | Source primaire macroéconomique | Format et API **non vérifiés** |
| **SNIS / DHIS2** (www.snisrdc.com, https://measureevaluation.cpc.unc.edu/his-strengthening-resource-center/country-profiles-1/the-democratic-republic-of-the-congo.html) | Données sanitaires de routine par zone de santé | Plateforme DHIS2, **accès public non confirmé** | Complétude partielle : 52,17 % des données de certains hôpitaux non saisies en janvier 2022 (OMS-AFRO, https://www.afro.who.int/sites/default/files/2022-01/BNIS%20n%C2%B03%20-%20Janvier%202022.pdf) **[secondaire]** | Pas de diffusion ouverte agrégée connue |
| **INSP** (Institut national de santé publique) | Bulletin de santé publique, annuaire électronique de la recherche en santé publique (juin 2025) | Site bsp.insp.cd | Surveillance épidémiologique | Pas de séries provinciales consolidées connues |
| **Ministère de l'ESURSI** | Portail numérique de l'enseignement supérieur, lancé le 30/03/2026 ; dossiers étudiants et diplômes (https://www.wearetech.africa/fr/fils/actualites/tech/rdc-centralisation-des-donnees-et-acces-au-savoir-les-enjeux-du-nouveau-portail-numerique-universitaire, lue) | Portail administratif | Gestion, pas statistique publique | Pas de statistiques ouvertes annoncées |
| **Ministère des Mines, « Country Window RDC »** (mars 2026, PanAfGeo+) | Données géoscientifiques et minières | Plateforme sectorielle **[secondaire]** | Programme récent | Hors statistiques socio-économiques |
| **ITIE RDC** | Données des industries extractives, politique de données ouvertes **ODC-By** (https://api.eiti.org/sites/default/files/attachments/politique_des_donnees_ouvertes_rdc.pdf) **[secondaire]** | Rapports et données ITIE | Une des rares politiques open data explicites en RDC | Sectoriel |
| **Portail open data gouvernemental** | **Aucun trouvé** (ni data.gouv.cd, ni opendata.cd). Le portail institutionnel www.republique.cd (2022) n'est pas un catalogue de données **[secondaire]** | — | — | — |

#### 2.2.2 Plateformes internationales

| Acteur | Couverture RDC | Diffusion | Ce qu'il ne fait pas |
|---|---|---|---|
| **HDX (OCHA)**, https://data.humdata.org/group/cod (403 pendant la mission) | Limites administratives (COD-AB), population (COD-PS), humanitaire, ACLED, HOT/OSM ; une capture indique 14 des 19 jeux de données « core » **[secondaire]** | CKAN, API, licences par jeu de données | Pas de séries socio-économiques longues ; orientation humanitaire ; qualité variable selon l'organisation qui dépose |
| **Banque mondiale** (WDI, SPI, Microdata Library) | Indicateurs nationaux (pas provinciaux), microdonnées d'enquêtes | API, CSV, CC BY 4.0 (déjà intégré dans le prototype) | Pas de niveau provincial ; dépend des remontées nationales |
| **BAD : Open Data for Africa / ODP 2.0** | Plateformes nationales lancées en 2013 pour 20 pays, puis étendues aux 54 pays (https://reliefweb.int/report/democratic-republic-congo/africa%E2%80%99s-information-highway-afdb-launches-open-data-platforms-20) ; formation SDMX et ODP 2.0 en juillet 2025 (https://allafrica.com/stories/202508140561.html) | Plateforme de type Knoema | **Aucune page RDC trouvée ou vérifiée** ; contenu RDC visible surtout via des miroirs Knoema **[secondaire]** |
| **DHS / MICS** | Enquêtes santé et ménages, niveau provincial (EDS 2023-24) | Rapports + microdonnées sous conditions | DHS interdit la redistribution des microdonnées (voir rapport 06) ; rdcdata ne peut publier que les **indicateurs** |
| **ACLED** (https://acleddata.com/country/democratic-republic-congo) | Événements violents, infranational | Accès sous conditions (rapport 06) | Intègre les données du Kivu Security Tracker de 01/2018 à 11/2023, puis **lacune après novembre 2023** : « unable to identify a suitable source to fill this gap » (https://acleddata.com/update-log/data-update-integration-data-kivu-security-tracker-acleds-democratic-republic-congo, lue) **[confirmé]** |
| **UN System Data Commons** (data.un.org, ouvert le 17/09/2026) et **Regional Data Commons for Africa** (CEA + UN DESA + Google, annoncé le 26/11/2025) | Agrégats nationaux des agences de l'ONU | Graphe de connaissances, compatible avec les outils d'IA | Niveau national ; non spécifique à la RDC ; déploiement africain **non confirmé** **[secondaire]** (https://uneca.org/node/11090 ; https://techcrunch.com/2026/09/17/un-turns-to-google-to-make-its-global-data-ready-for-ai-agents/) |
| **IHME GHDx** (https://ghdx.healthdata.org/geography/democratic-republic-congo) | Catalogue de références sur la santé | Métadonnées | Catalogue, pas entrepôt harmonisé |

#### 2.2.3 Recherche, société civile, universités

| Acteur | Production | Diffusion | Ce qu'il ne fait pas |
|---|---|---|---|
| **Ebuteli** (https://www.ebuteli.org/, lue), institut congolais indépendant, bureaux à Kinshasa et Goma | Sondages nationaux avec GeoPoll (vague 2 : du 27/10 au 18/11/2026, 1 350 personnes, 26 provinces) ; **Landila** (suivi des engagements de l'exécutif) ; **Talatala** (baromètre parlementaire) ; **Congomètre** (perceptions) ; baromètre sécuritaire | Rapports, notes, outils de visualisation | **Pas de jeux de données téléchargeables mentionnés** ; thématique politique, ce qui le rend partenaire possible mais distinct de la statistique socio-économique |
| **Groupe d'étude sur le Congo (GEC / CRG, NYU)** | Recherche sur la violence, la politique et l'économie politique ; partenaire du Kivu Security Tracker | Rapports bilingues | Pas d'entrepôt de données statistiques |
| **Kivu Security Tracker** (CRG, HRW, Bridgeway, Ebuteli) | Cartographie de la violence dans l'Est depuis 2017 | Site **mis hors ligne en novembre 2023** après une « vulnérabilité de sécurité » ; collecte suspendue (https://www.hrw.org/news/2023/11/09/dr-congo-system-vulnerability-kivu-security-tracker, lue) **[confirmé]** | **Leçon majeure pour rdcdata** : ne pas collecter soi-même de données sensibles sur des personnes ou des sources |
| **École de santé publique de Kinshasa (ESPK)**, **UNIKIN / INOHA** | Recherche, épidémiologie, évaluation ; protocoles d'accord de l'INOHA avec des programmes nationaux (https://fr.allafrica.com/stories/202610260363.html) | Articles scientifiques | **Aucun dépôt de données ouvert trouvé** |
| **OpenStreetMap RDC / HOT** (https://wiki.openstreetmap.org/wiki/FR:WikiProjet_Congo-Kinshasa, lue) | Communauté née à Kinshasa en janvier 2013 ; activations HOT dans les Kivu (2012), à Lubumbashi (2014-2015) et pendant les épidémies d'Ebola (2014, 2017, 2018-2020) ; site openstreetmap.cd | Données OSM (ODbL), HOT Export, HDX | Pas de statistiques ; wiki FR peu à jour (dernière modification le 15/12/2022). Le nombre de groupes locaux et l'enregistrement associatif en 2018 sont **[secondaire]** |

#### 2.2.4 Médias, data journalisme, vérification des faits

| Acteur | Rôle | Remarque |
|---|---|---|
| **Congo Check** (Goma, depuis 2018) | Vérification des faits en RDC, en RCA et au Congo-Brazzaville ; académie de formation gratuite ; évaluation IFCN positive avec des points à améliorer **[secondaire]** | Utilisateur naturel d'une base de chiffres sourcés |
| **Balobaki Check** (Kinshasa) | Prix congolais de vérification des faits avec l'UE (avril 2026) ; ateliers avec la délégation de l'UE (https://www.eeas.europa.eu/node/462480_en) **[secondaire]** | Partenaire possible pour la diffusion |
| **PesaCheck / Code for Africa** | Vérificateurs dans le pays en RDC parmi 15 pays (https://pesacheck-ui.dev.codeforafrica.org/about) ; bourse de fact-checking pour des journalistes de RDC en 2023 **[secondaire]** | Code for Africa forme aussi au data journalisme ; il a déjà couvert la déforestation en RDC |
| **Africa Data Hub** (Open Cities Lab, OpenUp, Media Hack, Orodata, Odipo Dev ; soutien de la Fondation Gates) (https://www.africadatahub.org/, lue) | Outils de données pour journalistes : Wazimap, observateurs de l'inflation et du climat, CKAN | **Aucune couverture de la RDC mentionnée** |

#### 2.2.5 Carte des lacunes (constat)

Ce que **personne** ne fait aujourd'hui pour la RDC **[déduit des tableaux ci-dessus]** :

1. **Séries provinciales harmonisées** sur le passage de 11 à 26 provinces (2015), en tables lisibles par machine. Les acteurs officiels publient des PDF et les acteurs internationaux restent au niveau national.
2. **Licence claire et formats ouverts** pour les chiffres officiels (SPI : 0,081 sur ces deux critères).
3. **Un catalogue de référence « où trouver quoi »** : un méta-catalogue des sources sur la RDC, avec leur licence, leur fréquence et leur dernier millésime.
4. **Séries historiques** (période coloniale, annuaires anciens, 1984) présentées à part des indicateurs actuels.
5. **Langues nationales** (lingala, swahili, et à terme kikongo et tshiluba) : aucun portail trouvé.
6. **API documentée, DOI, URL permanentes, graphiques intégrables** pour les données de la RDC.
7. **Pédagogie et appui aux médias et aux vérificateurs**, avec des chiffres prêts à citer.
8. **Suivi de la qualité** : signaler les incohérences entre sources (par exemple l'écart de 6,97 % dans la COD-PS, rapport 01).
9. **Données de violence après novembre 2023 dans les Kivu** (constat d'ACLED). **rdcdata ne doit PAS combler cette lacune lui-même** (voir §3(d)). Il peut seulement relayer des sources tierces, dans les conditions de leurs licences.

### 2.3 Benchmarks : portails nationaux africains et références globales

#### 2.3.1 Portails nationaux africains

| Pays | Ce qui existe | Enseignement pour rdcdata |
|---|---|---|
| **Kenya : KODI** (opendata.go.ke, 2011) | Lancé le 08/07/2011 par le président Kibaki. Ensuite : refus de fournir des données, qualité faible, puis portail **hors ligne** « faute de cadre juridique et de clarté sur l'institution hôte » (https://nation.africa/kenya/business/kenya-open-data-initiative-has-hit-a-dead-end-says-ps-835814 ; https://medium.com/datascience-blog/the-underplayed-outcomes-of-kenya-open-data-initiative-621f4eb9594a) **[secondaire]** | **Le risque de mort d'un portail est institutionnel, pas technique.** Il faut une entité juridique, une alimentation qui ne dépende pas d'une seule administration, et des données utiles dès le départ |
| **Kenya : KNBS** | Kenya Data Portal (recherche, cartes des comtés, téléchargement en masse), archive de microdonnées KeNADA, **résumés statistiques pour les 47 comtés** (https://www.knbs.or.ke/county-statistical-abstract/) ; paquet R tiers `knbsdata` (https://cran.r-universe.dev/knbsdata/doc/manual.pdf) **[secondaire]** | Le **résumé par entité infranationale** est le produit phare, équivalent à la page province. Un paquet R communautaire est apparu parce que les données étaient accessibles |
| **Nigeria : NBS** | Catalogue de microdonnées NADA : 79 enquêtes et 28 documents au 15/12/2026 (https://microdata.nigerianstat.gov.ng/) ; e-library ; liens vers un portail open data, la NSDP et un portail ODD **[secondaire]** | Plusieurs portails parallèles, dont la relation n'est pas claire. **À éviter : un seul point d'entrée** |
| **Afrique du Sud : Stats SA + Wazimap** | SuperWEB pour extraire des tableaux du recensement ; recensement 2022 publié le 10/10/2023, par phases ; **Wazimap** construit par OpenUp avec Media Monitoring Africa pour donner aux journalistes un contexte factuel sur chaque lieu (https://wazimap.com/faq ; https://github.com/OpenUpSA/wazimap) ; **Youth Explorer** (UCT SALDRU, OpenUp, **Stats SA**, 2017) **[secondaire]** | **Modèle le plus proche de rdcdata** : une société civile qui reformate la statistique officielle pour les médias, **en partenariat avec l'office statistique** (cas de Youth Explorer). Wazimap est open source, mais sa marque est protégée |
| **Rwanda : NISR** | **Calendrier de diffusion anticipée** publié chaque année (https://statistics.gov.rw/node/246) ; NADA avec DDI et Dublin Core (https://statistics.gov.rw/index.php/data-portals-e-gddssdds) **[secondaire]** | Le **calendrier public** est un marqueur de crédibilité. rdcdata doit publier le sien (mises à jour prévues) |
| **Ghana : GSS StatsBank** | **PX-Web**, lancé en 2023 avec l'appui de Statistics Denmark ; plus de 350 millions de statistiques du recensement 2021 ; tableaux et cartes personnalisés gratuits ; **Digital Census Atlas** construit sur l'API StatsBank (https://www.dst.dk/en/OmDS/consulting/news-from-international-consulting/2023/01-09-2023-launching-a-statistical-databank-is-not-an-everyday-event) **[secondaire]**. Score ODIN passé de 39 à 54 | Une **banque de tableaux interrogeable avec API** (logique SIDRA ou PX-Web) fait progresser fortement l'ouverture mesurée. C'est la cible fonctionnelle de rdcdata |

#### 2.3.2 Références globales

**Our World in Data (OWID)**, toutes les pages ci-dessous lues **[confirmé]** :

- **Structure** : le site est édité par la **Global Change Data Lab (GCDL)**, association caritative enregistrée en Angleterre et au pays de Galles (n° 1186433). Les **éditeurs scientifiques** sont des chercheurs de l'Université d'Oxford (https://ourworldindata.org/funding).
- **Financement** : subventions (Wellcome, Gates, Skip Foundation, Coefficient Giving, Mohn Westlake ; auparavant Quadrature, Y Combinator, GiveWell) et **dons de lecteurs** (plus de 4 000 donateurs). Les comptes audités figurent dans le Trustees' Annual Report (https://ourworldindata.org/funding).
- **Trajectoire** (https://ourworldindata.org/history-of-our-world-in-data) :
  - 2011 : début de la collecte ;
  - 2014 : lancement public, subvention Nuffield ;
  - 2015 : le projet **faillit s'arrêter** et est sauvé par un financement participatif de **26 086 $ (139 donateurs)** ;
  - 2016 : subvention Gates d'un an ;
  - 2018 : création de la GCDL, entrée chez Y Combinator ;
  - 2019 : plus de 70 000 variables.

  Facteurs de référence cités par la page : citations dans *Science*, *PNAS*, *QJE* et *The Lancet* ; base centrale mise à jour ; usage en classe ; **classement en tête des résultats de recherche**.
- **Ampleur** : plus de 120 thèmes et plus de 14 000 graphiques interactifs (https://ourworldindata.org/coverage). Environ **12 citations académiques par jour en 2025** et des dizaines de millions de lecteurs par an **[secondaire : offres d'emploi et page d'enquête OWID, extraits de recherche]**.
- **Produits** (https://ourworldindata.org/faqs) :
  - données et graphiques OWID sous **CC BY**, données tierces sous la licence de leur fournisseur ;
  - instructions de citation sur chaque graphique (« Learn more about this data ») ;
  - **intégration en iframe**, en version vivante ou archivée ;
  - URL directes en CSV et en JSON pour les métadonnées ;
  - téléchargement en PNG et SVG.

  APIs : Charts, Tables, Indicators, Search, plus le paquet Python `owid-catalog`, toutes signalées « en développement actif » (https://docs.owid.io/projects/etl/api/).
- **Point d'attention** : le code du **Grapher n'est pas sous licence libre** (la réutilisation exige l'accord écrit de la GCDL). rdcdata, sous Apache-2.0, se distingue sur ce point.

**Gapminder** (fondation à but non lucratif à Stockholm) : financement mixte par projets, dons et revenus de conférences et de conseil. Contenus sous **CC BY 4.0** avec l'attribution « CC-BY GAPMINDER.ORG ». Dollar Street : environ 30 000 photos sous Creative Commons (https://www.gapminder.org/free-material/ ; https://www.gapminder.org/about/about-gapminder/supporters/) **[secondaire]**. Enseignement : **la pédagogie** (outils, matériel gratuit pour les enseignants) crée une audience durable.

#### 2.3.3 Qu'est-ce qui fait qu'un portail devient « la référence » ?

Synthèse **[déduit des cas ci-dessus]** :

| Facteur | Preuve dans les benchmarks | Traduction pour rdcdata |
|---|---|---|
| **Exhaustivité et point d'entrée unique** | OWID : 120 thèmes ; NBS : la dispersion des portails nuit | Un seul domaine, un catalogue global, y compris les données qu'on ne republie pas (fiche « source externe ») |
| **Fiabilité démontrable** | OWID : sources et transformations indiquées sur chaque graphique | Provenance par observation, journal public des corrections, méthodologie ouverte (rapport 06) |
| **Citabilité** | OWID : instructions de citation partout | DOI par millésime, URL permanentes, CITATION.cff, bouton « Citer » |
| **Accès machine** | Ghana : StatsBank et son API servent de base à d'autres produits (Atlas) ; Kenya : paquet R communautaire | API OpenAPI, téléchargement en masse, paquets R et Python |
| **Licence claire** | Critère ODIN et SPI ; DPG Standard | Licence affichée par jeu de données |
| **Régularité** | Calendrier NISR | Calendrier public des mises à jour et « dernière mise à jour » visible |
| **Médias et réutilisation** | Wazimap est né d'un besoin des journalistes ; intégration OWID | Graphiques intégrables, kits pour journalistes, partenariats avec Congo Check et Balobaki |
| **Référencement (SEO)** | OWID est en tête des résultats de recherche | Pages statiques par indicateur et par province, données structurées schema.org `Dataset` (rapport 06) |
| **Pérennité institutionnelle** | KODI est mort faute d'institution hôte ; OWID a été sauvé par une entité caritative et des dons | Entité juridique, plusieurs bailleurs, coûts fixes minimes |
| **Neutralité et indépendance** | Oxford comme éditeur scientifique d'OWID | Conseil scientifique, charte éditoriale, transparence des financements |

### 2.4 Produits pour devenir la référence : état de l'art

- **DOI** :
  - **Zenodo** (CERN, financé par l'UE) : gratuit, limite de 50 Go par enregistrement (100 Go exceptionnellement), API OAI-PMH. L'intégration GitHub **archive chaque release et lui attribue un DOI de version**, plus un **DOI de concept** commun à toutes les versions. On ne peut pas réserver un DOI avant la release. Sources : https://www.openaire.eu/zenodo-guide ; https://support.zenodo.org/help/en-gb/1-upload-deposit/80-what-are-the-size-limitations-of-zenodo ; https://rue-a.github.io/github-zenodo-integration/documentation **[secondaire]**. La page d'aide officielle https://help.zenodo.org/docs/github/enable-repository/ renvoyait **404**.
  - **DataCite en direct** : 2 000 €/an d'adhésion + 200 à 700 €/an de frais d'infrastructure selon le pays, **sans frais par DOI** sous 100 000 DOI par an. L'adhésion via un consortium est gratuite, mais les frais d'infrastructure restent dus (https://datacite.org/fee-model/, lue) **[confirmé]**.
  - **Conclusion [déduit]** : Zenodo suffit jusqu'en 2028. DataCite ne se justifie que si l'on veut des DOI sous un préfixe propre, avec des URL de destination sur rdcdata.org.
- **GitHub** documente le fichier `CITATION.cff` et le lien avec Zenodo (https://docs.github.com/en/repositories/archiving-a-github-repository/referencing-and-citing-content) **[secondaire, non ouvert]**.
- **Digital Public Goods (DPG) Standard**, 9 critères (https://www.digitalpublicgoods.net/submission-guide, lue) **[confirmé]** :
  1. pertinence pour les ODD ;
  2. licence ouverte ;
  3. propriété claire ;
  4. indépendance de plateforme ;
  5. documentation ;
  6. extraction de données en format non propriétaire (CSV, JSON) ou par API ;
  7. vie privée ;
  8. standards ;
  9. « ne pas nuire ».

  Avantages : inscription au registre DPG, communauté de porteurs de projets. Le statut est valable un an. Point à surveiller : la **dépendance à Cloudflare** au regard du critère 4. Il faut documenter qu'on peut remplacer Cloudflare par des briques ouvertes (SQLite, S3) **[déduit]**.
- **SDMX** : la BAD forme les pays africains à SDMX et à ODP 2.0 (2025). Le rapport 01 recommande de reprendre les concepts SDMX 3.0. Un **export SDMX-CSV ou SDMX-JSON en lecture seule** faciliterait l'échange avec la BAD, l'INS et l'ONU **[déduit]**.
- **PX-Web** (Ghana) et **NADA** (Rwanda, Nigeria, INS selon le SPI) sont les standards de fait des offices statistiques africains. Ce sont des **interlocuteurs techniques** de rdcdata, pas des choix de pile (la pile est imposée : Cloudflare).
- **Graphiques intégrables** : modèle de l'iframe OWID, en version vivante ou archivée, sans bandeau de cookies (https://ourworldindata.org/faqs).

### 2.5 Pérennité

#### 2.5.1 Statut juridique possible

| Option | Base | Points forts | Points faibles |
|---|---|---|---|
| **ASBL de droit congolais** | **Loi n° 004/2001 du 20/07/2001**. La personnalité juridique est accordée par le **ministre de la Justice** après **avis favorable du ministre du secteur**. Cet avis vaut autorisation provisoire de fonctionner pendant 6 mois, après quoi l'accord est réputé acquis (https://www.icnl.org/wp-content/uploads/Democratic-Republic-of-the-Congo_law2001.pdf ; https://droitcongolais.info/files/211.07.01-Arrete-du-20-juillet-2001_ASBL.pdf) **[secondaire : texte non lu intégralement]** | Légitimité nationale ; interlocuteur naturel de l'INS ; éligible aux financements « société civile locale » | Procédure longue. Le « ministre du secteur » serait probablement le **Plan** (tutelle de l'INS), ce qui crée une dépendance politique **[déduit]** ; gestion bancaire et fiscale à étudier |
| **Association étrangère** (par exemple une ASBL belge) | Code des sociétés et des associations. Dépôt au greffe du tribunal de l'entreprise, **168,31 € TTC** (période du 01/03/2024 au 28/02/2025), sans capital (https://justice.belgium.be/fr/themes_et_dossiers/societes_associations_et_fondations/associations/asbl/statuts ; https://ejustice.just.fgov.be/img_2024/pdf/2024_asbl.pdf) **[secondaire]** | Création rapide et peu coûteuse ; accès aux bailleurs européens ; isolation juridique face aux pressions | Pour **opérer en RDC**, une association étrangère a besoin d'un **décret présidentiel** (art. 30 de la loi 004/2001, https://actualite.cd/2020/05/10/en-rdc-lautorisation-une-asbl-etrangere-dexercer-ses-activites-releve-des-prerogatives) **[secondaire]** ; risque de perception « étrangère » |
| **Association loi 1901 (France)** | — | Comparable à l'option belge | **Non étudiée dans cette mission** |
| **Parrainage fiscal** (Open Source Collective) | Hôte fiscal pour les projets open source, environ **10 %** de frais d'hébergement plus les frais de paiement **[secondaire]** | Démarrage immédiat, transparence des comptes | Le modèle reste fragile : l'**Open Collective Foundation a été dissoute fin 2024** (https://blog.opencollective.com/open-collective-official-statement-ocf-dissolution/) ; inadapté à de gros financements |
| **Hébergement par une université ou un institut** (modèle OWID-Oxford) | Convention avec l'UNIKIN, l'ESPK, ou une université belge ou française | Crédibilité scientifique ; accès aux financements de recherche | Gouvernance partagée ; lenteurs administratives |

#### 2.5.2 Financements possibles (état vérifié)

| Source | Ce qui a été vérifié | Pertinence pour rdcdata |
|---|---|---|
| **Banque mondiale, Global Data Facility (GDF)** | Fonds fiduciaire multi-bailleurs qui succède au TFSCB (432 subventions, plus de 100 M$, 1999-2021) (https://www.worldbank.org/en/programs/global-data-facility) **[secondaire]** | Finance surtout les **systèmes statistiques nationaux** : accès **indirect**, via un projet de l'INS dont rdcdata serait prestataire ou partenaire de diffusion **[déduit]** |
| **Banque mondiale, portefeuille RDC** | 8,2 Md$ (25 projets) au 25/09/2026 ; projet de transformation numérique avec un volet gouvernance des données **[secondaire]** | Volet diffusion et données ouvertes, à explorer avec la SNGD |
| **BAD** | Soutien prioritaire au RGPH-2 ; programme Africa Information Highway / ODP **[secondaire]** | Partenaire naturel pour la diffusion du recensement et l'interopérabilité SDMX |
| **Fondation Gates** | Soutient OWID, Africa Data Hub, Open Data Watch (2026) **[confirmé / secondaire]** | Bailleur de l'écosystème données en Afrique : **cible prioritaire** |
| **Hewlett** | 1 M$ à Open Data Watch (2023-2026) ; stratégie « evidence-informed policymaking » ; décaissements en baisse de 17,8 % en 2024 (OCDE) **[secondaire]** | Possible, mais en contraction |
| **Google.org** | 2,25 M$ en novembre 2025 : 1,5 M$ à PARIS21 (formation IA des offices statistiques ; Ghana, Rwanda, Sénégal prioritaires) et 0,75 M$ à la CEA pour le Data Commons africain **[secondaire]** | Rendre les données de rdcdata **compatibles avec Data Commons** (schéma, API) ouvre une porte |
| **Wellcome** | Bailleur d'OWID **[confirmé]** | Volet santé |
| **Mozilla Foundation** | Africa Mradi classé parmi les « programmes passés » ; dernières subventions Afrique trouvées en 2024 **[secondaire]** | **Faible** à court terme |
| **Open Society Foundations** | **Non vérifié** dans cette mission | À étudier |
| **UE (Global Gateway), AFD, Enabel, GIZ** | Rien trouvé de spécifique sur l'appui à l'INS ou à la statistique en RDC en 2024-2025. AFD : 558 M€ d'engagements cumulés en RDC fin 2024. L'UE finance le fact-checking (Balobaki) **[secondaire]** | Pistes : volets gouvernance et médias plutôt que statistique pure ; contacts à prendre avec les délégations |
| **Ambassades** (exemple : la Norvège finance l'initiative Walinzi d'Ebuteli) | **[confirmé, page Ebuteli]** | Petites subventions de démarrage |
| **Clearinghouse for Financing Development Data** (smartdatafinance.org, PARIS21 et Open Data Watch, réseau de Berne) | Plateforme pour suivre les financements dédiés aux données (https://unstats.un.org/unsd/undataforum/blog/worlds-first-platform-to-track-sdg-data-financing-launched-at-unwdf/) **[secondaire]** | **Outil de prospection** : y repérer les bailleurs actifs en RDC |
| **Dons individuels et diaspora** | Le cas OWID de 2015 montre que la communauté peut sauver un projet | Complément, pas socle |

#### 2.5.3 Coûts d'exploitation

- **Infrastructure** (rapport 02) : Workers Paid à **5 $/mois minimum**, qui inclut 10 M de requêtes. R2 sans frais de sortie de données, à 0,0185 $/Go-mois. D1 avec 5 Go inclus. **Coût d'infrastructure du MVP : environ 60 à 150 $/an**, plus le domaine **[déduit à partir des tarifs du rapport 02]**.
- **DOI** : 0 € avec Zenodo.
- **Le vrai coût est humain [déduit, hypothèses non sourcées]** :
  - phase bénévole : moins de 1 000 $/an hors temps donné ;
  - phase 1 (2027-2028) : 1 à 2 ETP (ingénieur de données + éditeur ou statisticien), en partie en RDC ;
  - phase 2 (2029-2030) : 4 à 6 ETP (données, développement, édition multilingue, partenariats).

  Les montants dépendent des salaires locaux et doivent être chiffrés dans un plan d'affaires.

#### 2.5.4 Relation avec l'INS

- Le cadre a changé en 2026. L'INS est l'« Autorité statistique principale », délivre un **visa statistique** et coordonne le système statistique national (rapport 06).
- **Sans le texte intégral, on ignore** si la loi :
  1. réserve le terme « statistiques officielles » ;
  2. soumet au visa toute **diffusion** de statistiques, ou seulement leur **production** par enquête ;
  3. contient une licence de réutilisation.
- Précédents de complémentarité **[secondaire]** :
  - **Youth Explorer**, co-développé avec Stats SA ;
  - **Wazimap**, qui reformate le recensement sud-africain ;
  - **Digital Census Atlas**, construit sur l'API StatsBank au Ghana.
- **Ce que rdcdata peut offrir à l'INS [déduit]** :
  - numérisation et structuration de ses annuaires en PDF, avec relecture par l'INS ;
  - hébergement à coût quasi nul d'une **vitrine ouverte**, avec la mention « source : INS » ;
  - appui à la diffusion du RGPH-2 ;
  - mesure de la réutilisation (statistiques d'usage) ;
  - amélioration mécanique du score ODIN et SPI de la RDC (lisibilité par machine, licence), **si** l'INS publie lui-même ou reconnaît le canal.

#### 2.5.5 Risques politiques et neutralité (constat)

- Les statistiques de **population**, d'**ethnie**, de **conflit** et d'**élections** sont sensibles en RDC. Le recensement est explicitement présenté comme un outil de décision politique **[secondaire, presse]**.
- L'**incident du Kivu Security Tracker** (2023) montre que même des organisations expérimentées s'exposent quand elles détiennent des données liées à des personnes ou à des sources.
- La production d'**opinions et de sondages** (Ebuteli) a une portée politique directe. rdcdata doit rester sur les **faits statistiques sourcés**.
- **Échéance électorale** : les prochaines élections générales sont attendues vers fin 2028, selon le cycle quinquennal après décembre 2023 **[déduit, à vérifier]**. Il faut s'attendre à une forte pression sur les chiffres (population par province, répartition des sièges).

---

## 3. Recommandations pour rdcdata.org

### (a) Carte de l'écosystème et lacunes à combler

**R1. Publier un « méta-catalogue des sources sur la RDC » dès le MVP.**
- Une fiche par source, pour chaque acteur des §2.2.1 à 2.2.4 : producteur, thèmes, niveau géographique, couverture temporelle, format, licence, URL, dernier millésime connu, statut (« intégré », « prévu », « référencé seulement », « inaccessible »).
- Justification : aucun acteur ne le fait (§2.2.5, point 3). Cela crée une autorité immédiate, même avant de disposer de beaucoup de séries. Les sources sous licence restrictive (DHS, ACLED) sont référencées sans être republiées, ce qui respecte le rapport 06.
- Mise en œuvre : une table `sources` dans le schéma, à côté de `datasets`, avec des champs DCAT (rapport 01). Une page par source, servie par le Worker.

**R2. Cibler explicitement les lacunes 1 à 8 du §2.2.5 dans la feuille de route** et **exclure la lacune 9** (production de données de conflit). Celle-ci n'est traitée que par des liens vers ACLED et le Kivu Security Tracker.

**R3. Tenir à jour la carte de l'écosystème** : ce rapport sert de première version ; la revoir chaque année. Prévoir une page publique « Écosystème » qui crédite et renvoie vers les autres acteurs (bonne pratique de non-concurrence).

### (b) Proposition de valeur et positionnement

**R4. Énoncé de positionnement (à valider par le porteur du projet) :**
> « rdcdata.org rassemble, harmonise et rend réutilisables les données publiques sur la République démocratique du Congo — par province, sur la durée, en quatre langues — avec la source, la méthode et la licence de chaque chiffre. Nous ne produisons pas de statistiques officielles : nous les rendons accessibles. »

Justification : cela répond au vide « lisible par machine et sous licence » (SPI 0,081), évite le conflit avec la loi 26/015 (statistique officielle = INS) et s'inspire de la position d'OWID, qui agrège des sources tierces et cite systématiquement.

**R5. Cinq différenciateurs à défendre** (aucun acteur actuel ne les combine) :
1. **niveau provincial harmonisé** entre 11 et 26 provinces, avec des tables de correspondance publiées ;
2. **multilinguisme** (FR, LN, SW, EN) ;
3. **profondeur historique**, séparée et étiquetée « référence historique » ;
4. **citabilité** : DOI, URL permanentes, CITATION.cff ;
5. **logiciel libre de bout en bout** (Apache-2.0), contrairement au Grapher d'OWID.

**R6. Publics prioritaires**, dans cet ordre :
1. journalistes et vérificateurs (Congo Check, Balobaki, PesaCheck) ;
2. chercheurs et étudiants (ESPK, UNIKIN, diaspora) ;
3. ONG et agences ;
4. administrations provinciales ;
5. grand public.

Justification : Wazimap et OWID ont grandi par les médias et l'enseignement.

**R7. Ne jamais présenter rdcdata comme « officiel ».**
- Afficher sur chaque chiffre la mention « Source : [producteur] — compilé par rdcdata ».
- Utiliser des badges : « officiel (publié par l'INS) », « international », « compilé ou estimé par rdcdata ».
- Justification : loi 26/015 et visa statistique (rapport 06), et éviter la confusion qui pourrait justifier une interdiction.

### (c) Feuille de route « devenir la référence » 2027-2030

Les jalons sont des **propositions [déduit]**. Les indicateurs de résultat sont mesurables.

| Période | Produits | Partenariats et institutionnel | Indicateurs de résultat |
|---|---|---|---|
| **T1 2027 (MVP)** | Environ 30 indicateurs par province ; pages permanentes par indicateur et par province ; téléchargement CSV et Parquet en masse ; bouton « Citer » ; page licences ; méthodologie ; **méta-catalogue (R1)** ; `CITATION.cff` ; **release GitHub du paquet de données, archivée sur Zenodo avec un DOI par millésime** | Choix et création de l'entité juridique (R12) ; compte organisation sur HDX pour y republier les jeux dérivés ; premiers contacts avec l'INS (R14) | Jeux de données avec DOI : 100 % ; délai moyen entre publication par la source et intégration ; chaque observation reliée à sa source : 100 % |
| **T2-T4 2027** | **API publique v1 documentée en OpenAPI** (lecture seule, limitation de débit) ; graphiques intégrables (iframe, version vivante ou archivée) ; **calendrier public des mises à jour** ; journal public des corrections ; lettre d'information mensuelle ; kit journalistes (fiches « chiffre clé + source ») | Protocoles avec 2 ou 3 médias ou vérificateurs (Congo Check, Balobaki, PesaCheck) ; OSM RDC pour les limites et localités ; candidature **DPG** ; dépôt d'une note de concept auprès de 3 bailleurs (Gates, Banque mondiale, ambassades) | Nombre d'utilisateurs de l'API ; nombre de citations dans la presse ; nombre d'abonnés à la lettre |
| **2028** | Paquets **Python** (`rdcdata`) et **R** ; **export SDMX-CSV** pour les jeux principaux ; plus de 100 indicateurs ; premiers **annuaires INS numérisés** avec relecture ; contenus pédagogiques (« comprendre un taux », « lire une carte ») en 4 langues ; **dispositif de veille électorale neutre** (population et indicateurs de contexte, sans commentaire) | **Convention avec l'INS** (R14) ; conseil scientifique constitué (R16) ; convention avec une université (ESPK ou UNIKIN) pour des stages et la validation ; premier financement pluriannuel | Taux d'indicateurs à jour par rapport au calendrier ; citations académiques (Google Scholar) ; mentions dans les médias |
| **2029** | Niveau **territoire** (environ 145 territoires) quand les sources le permettent ; séries historiques étendues ; **résultats du RGPH-2** intégrés dès leur publication par l'INS, si le calendrier le permet ; schéma compatible avec Data Commons | Partenariat BAD ou CEA sur l'interopérabilité ; formation des journalistes avec Code for Africa ; **auto-évaluation selon la grille ODIN** | Couverture thématique (part des domaines ODIN couverts) ; usage des paquets (téléchargements PyPI et CRAN) |
| **2030** | Plateforme de référence : banque de tableaux interrogeable de type SIDRA ou PX-Web, API v2, préfixe DOI propre si le volume le justifie (DataCite, R11) | Gouvernance stabilisée (conseil d'administration, conseil scientifique, rapport annuel audité) ; financement diversifié (aucun bailleur au-dessus de 40 %) | rdcdata **cité comme source** par des organisations internationales ou nationales ; classement en tête des recherches « population [province] RDC » |

**R8. API et accès machine.**
- API REST en lecture seule, décrite par un fichier **OpenAPI 3** versionné dans le dépôt.
- Endpoints alignés sur le modèle SDMX du rapport 01 : `dataflow`, `series`, `observations`, `areas`, `sources`.
- Réponses en CSV et en JSON.
- Justification : critère 6 du DPG, facteur « accès machine » du §2.3.3, exemple de l'API StatsBank qui sert de base à d'autres produits.

**R9. Téléchargements en masse.** Un paquet par thème et par millésime (Parquet + CSV + `datapackage.json` Frictionless, rapport 06), servi depuis R2 (sans frais de sortie). Ce même paquet est la release archivée sur Zenodo.

**R10. Politique de citation.**
- Formulation standard par jeu de données, avec le DOI de version, plus la citation de la source primaire, sur le modèle d'OWID : citer **les deux**.
- Les URL permanentes ne changent jamais, et l'on redirige en cas de renommage.
- Le DOI de concept désigne « la dernière version », le DOI de version désigne un millésime précis.

**R11. DOI : Zenodo d'abord, DataCite plus tard.** Zenodo est gratuit et intégré à GitHub. DataCite en direct coûte 2 000 €/an + 200 à 700 €/an, ou seulement les frais d'infrastructure via un consortium. On ne le réévalue qu'en 2029-2030.

### Pérennité (recommandations structurelles)

**R12. Créer une entité juridique en 2027**, de préférence selon un **schéma double** :
- une **ASBL de droit congolais**, pour la légitimité locale et la relation avec l'INS ;
- une **structure de soutien à l'étranger** (ASBL belge ou association française), ou un hôte fiscal transitoire, pour recevoir les fonds internationaux et protéger les actifs (domaine, dépôts).

Points à faire valider par un juriste congolais :
- le ministère de tutelle sectorielle pour l'avis favorable ;
- le régime de l'art. 30 de la loi 004/2001 si une structure étrangère opère en RDC.

Justification : la mort de KODI faute d'institution hôte, et le sauvetage d'OWID par une entité caritative.

**R13. Modèle de financement à quatre piliers** :
1. subventions de base pluriannuelles (Gates, Wellcome, Hewlett, ambassades) ;
2. contrats de service public, comme la numérisation et la diffusion pour l'INS ou des projets financés par la Banque mondiale ou la BAD, sans jamais vendre l'accès aux données ;
3. dons individuels et diaspora ;
4. formations.

**Règle : les données et l'API restent gratuites.** Publier les financements chaque année. Utiliser smartdatafinance.org pour la prospection.

**R14. Relation avec l'INS : complémentarité formalisée.**
- 2027 : présentation du projet, en mettant l'accent sur la vitrine ouverte et la mention de la source.
- 2028 : **convention** fixant :
  1. le droit de republier les tableaux de l'INS sous une licence explicite ;
  2. un circuit de relecture des extractions de PDF ;
  3. le rôle de rdcdata comme canal de diffusion complémentaire, sans visa sur des statistiques produites par rdcdata ;
  4. un siège d'**observateur** de l'INS au conseil scientifique.

Justification : loi 26/015 ; précédents Youth Explorer / Stats SA et Atlas / StatsBank.

**R15. Coûts fixes minimaux.** Rester sous environ 200 $/an d'infrastructure jusqu'à 2028 (rapport 02). Tout coût variable doit être plafonné par des alertes de facturation Cloudflare, à configurer par le porteur du projet.

**R16. Gouvernance.**
- **Conseil d'administration** restreint.
- **Conseil scientifique** de 5 à 7 personnes : statisticiens, démographes, historiens, au moins 50 % de personnes basées en RDC, un observateur de l'INS.
- **Charte éditoriale** publique.
- **Politique de conflits d'intérêts.**

Modèle : Oxford comme éditeur scientifique d'OWID.

### (d) Risques et garde-fous de neutralité

**R17. Charte de neutralité** (publique, versionnée dans `docs/`) :
1. **Faits sourcés uniquement** : aucun classement de personnalités, aucun commentaire politique, aucun sondage d'opinion produit par rdcdata.
2. **Égalité de traitement des sources** : quand plusieurs sources divergent (INS, ONU, Banque mondiale), on les **affiche toutes** avec leur méthode, sans en choisir une « vraie » sans le justifier.
3. **Données ethniques** : uniquement patrimoine, langue, histoire et géographie, **jamais de décomptes liés à la politique actuelle** (contexte commun ; rapport 06, art. 195 du Code du numérique).
4. **Pas de collecte d'événements de conflit ni de données sur des personnes.** On fait des liens vers ACLED et le Kivu Security Tracker. Leçon de l'incident de 2023.
5. **Séparer la représentation politique** : population par province, oui ; projections de sièges, non.
6. **Périodes électorales** : gel des changements de méthode six mois avant le scrutin ; toute révision de données sensibles est accompagnée d'une note publique.
7. **Transparence financière** : liste des bailleurs et des montants. **Refus des financements partisans** (partis, candidats, entreprises en conflit d'intérêts direct, par exemple minières sur des données minières).
8. **Corrections** : journal public, signalement par n'importe qui, délai de réponse annoncé.

**R18. Sécurité des personnes.**
- Aucun compte utilisateur au MVP (rapport 06).
- Aucune donnée personnelle de contributeurs exposée.
- Pour les partenaires de terrain (extraction de PDF, collecte de documents), protocole de sécurité et pseudonymat si nécessaire.

**R19. Résilience face à une pression ou une coupure.**
- Miroirs : Zenodo (archive DOI), GitHub, HDX.
- Garder le domaine `.org` sous le contrôle de l'entité juridique.
- Enregistrer de façon défensive `rdcdata.cd` (rapport 06).
- Documenter la procédure de reprise : la base peut être reconstruite à partir de R2 et du dépôt.

---

## 4. Risques et points d'attention

| Risque | Probabilité / impact [déduit] | Garde-fou |
|---|---|---|
| **Conflit avec l'INS ou la loi 26/015** (diffusion sans visa, confusion avec l'officiel) | Moyenne / élevé | R7, R14 ; lecture du texte intégral de la loi dès qu'il est disponible |
| **Instrumentalisation politique** (population par province, élections de 2028) | Moyenne / élevé | R17 (points 1, 2, 5 et 6) ; conseil scientifique |
| **Atteinte à des personnes ou à des sources** (cas du Kivu Security Tracker) | Faible si R17-4 est appliqué / très élevé | Aucune collecte de données sensibles |
| **Mort par épuisement** (projet porté par une seule personne, comme KODI ou OWID en 2015) | Élevée sans entité juridique / fatal | R12, R13 ; documentation exhaustive (déjà en cours) |
| **Dépendance à un bailleur** ou à un fournisseur (Cloudflare) | Moyenne / moyen | R13 (aucun bailleur au-dessus de 40 % en 2030) ; documenter des alternatives ouvertes (critère DPG 4) |
| **Doublon avec une future initiative officielle** (portail SNGD 2028, Data Commons africain, ODP de la BAD) | Moyenne / moyen | Interopérabilité (SDMX, Data Commons) ; se positionner comme **fournisseur** de ces plateformes, pas comme rival |
| **Erreurs d'extraction de PDF** qui entament la crédibilité | Élevée au début / élevé | Revue humaine obligatoire (rapport 06) ; journal des corrections ; badge « extrait d'un PDF » |
| **Licences restrictives mal respectées** (DHS, ACLED) | Moyenne / élevé (retrait, litige) | Classes de licences (rapport 06) ; méta-catalogue pour référencer sans republier |
| **Perception « projet étranger »** si l'entité est hors RDC | Moyenne / moyen | ASBL congolaise, équipe et conseil majoritairement en RDC, langues nationales |
| **Données de recensement anciennes** (1984) présentées comme actuelles | Élevée / élevé | Étiquette « référence historique » ; date de référence affichée sur chaque chiffre |

---

## 5. Questions ouvertes

1. **Texte intégral de l'ordonnance-loi 26/015** : la loi encadre-t-elle la **diffusion** par des tiers ? Le « visa statistique » s'applique-t-il à des compilations ? Existe-t-il une licence de réutilisation ? À obtenir au Journal officiel ou auprès de l'INS.
2. **Site de l'INS** : contenu réel de ins-rdc.org (403 pendant la mission), existence et URL du **catalogue NADA** signalé par le SPI (D2.4 = 1), existence d'un calendrier de diffusion. À vérifier manuellement dans un navigateur.
3. **SNDS** : une SNDS-2 est-elle en préparation ou adoptée ? Avec quels partenaires (PARIS21, AFRISTAT, Banque mondiale) ?
4. **SNIS / DHIS2** : un tableau de bord public existe-t-il ? Quelles sont les conditions d'accès aux agrégats provinciaux ?
5. **BAD Open Data for Africa** : la plateforme RDC existe-t-elle encore (ODP 2.0) ? Quelle est son URL ?
6. **RGPH-2** : calendrier de dénombrement et de publication ; politique de diffusion (tableaux, microdonnées, licence).
7. **Statut juridique** : ASBL congolaise, structure étrangère, ou les deux ? Quel ministère sectoriel donnerait l'avis favorable ? Le porteur du projet réside-t-il en RDC ou à l'étranger ? Une consultation d'un juriste congolais est nécessaire.
8. **Gouvernance** : composition du conseil scientifique ; place de l'INS (observateur ou membre).
9. **Positionnement sur les sondages et les données politiques** (Ebuteli) : référencer seulement, ou intégrer des séries ? La recommandation actuelle est de référencer seulement.
10. **Calendrier électoral** : date des prochaines élections générales, à confirmer auprès de la CENI.
11. **Open Society Foundations, Global Gateway, Enabel, GIZ, AFD** : aucun programme statistique en RDC n'a été trouvé. Des contacts directs sont à prendre.
12. **ODIN** : confirmer le score de la RDC en 2024/25 (37 / 36 / 38, 165e rang) directement sur le site ODIN, dont le rendu JavaScript n'a pas pu être lu.
13. **Langues** : à quelle étape ajouter le kikongo et le tshiluba ?

---

## 6. Sources

| URL | Statut |
|---|---|
| https://raw.githubusercontent.com/worldbank/SPI/master/03_output_data/SPI_index.csv | **lue** (fichier officiel, 1 requête ; valeurs mesurées) |
| https://api.worldbank.org/v2/country/CD/indicator/IQ.SPI.OVRL | **inaccessible** (délai dépassé) |
| https://data.worldbank.org/indicator/IQ.SPI.OVRL?locations=CD-XM | **inaccessible** (403) |
| https://www.worldbank.org/en/programs/statistical-performance-indicators/about-spi | extrait de recherche seulement |
| https://odin.opendatawatch.com/rankings | lue, mais **vide** (rendu JavaScript) ; chiffres issus d'un extrait de recherche |
| https://odin.opendatawatch.com/Report/countryProfileUpdated/COD?year=2022 | lue, mais **vide** ; chiffres issus d'un extrait de recherche |
| https://odin.opendatawatch.com/Report/countryProfileUpdated/COD?year=2024 | lue, mais **vide** |
| https://launchbaseafrica.com/2025/08/14/where-is-the-best-official-data-in-africa-the-answer-has-changed/ | lue |
| https://www.dst.dk/en/consulting/news-from-international-consulting/2025/27-05-2025-Ghana-and-Morocco-Advance-In-Open-Data | **inaccessible** (délai dépassé) ; extrait de recherche |
| https://www.dst.dk/en/OmDS/consulting/news-from-international-consulting/2023/01-09-2023-launching-a-statistical-databank-is-not-an-everyday-event | extrait de recherche seulement |
| https://blogs.worldbank.org/en/opendata/better-data-development-solutions-capacity-building-democratic-republic-congo | lue |
| https://plan.gouv.cd/wp-content/uploads/2026/07/Rapport-annuel.pdf | extrait de recherche seulement |
| https://capacity.desa.un.org/node/5361 | extrait de recherche seulement |
| https://unstats.un.org/unsd/dnss/docViewer.aspx?docID=2237&catID=301 | **inaccessible** (404) |
| https://www.uneca.org/eca-events/sites/default/files/resources/documents/TICID/drc-capacity-building-workshops-data-governance/agenda_13_novembre_2025.pdf | extrait de recherche seulement |
| https://www.uneca.org/eca-events/stories/eca-officially-hands-over-national-data-governance-strategy-government-drc | extrait de recherche (navigation seulement) |
| https://ins.cd | **inaccessible** (domaine introuvable) |
| https://ins-rdc.org | **inaccessible** (403) |
| https://web.archive.org/web/2026/https://ins-rdc.org/ | **inaccessible** (outil bloqué) |
| https://dhsprogram.com/pubs/pdf/PR156/PR156.pdf | extrait de recherche (adresse du site de l'INS) |
| https://www.undp.org/fr/node/222216 | extrait de recherche |
| https://www.undp.org/sites/g/files/zskgke326/files/2026-02/undp-cd-rapport_final_ecvm_rdc_2024_1.pdf | extrait de recherche |
| https://data.humdata.org/group/cod | **inaccessible** (403) ; extrait de recherche |
| https://reliefweb.int/report/democratic-republic-congo/africa%E2%80%99s-information-highway-afdb-launches-open-data-platforms-20 | extrait de recherche |
| https://allafrica.com/stories/202508140561.html | extrait de recherche |
| https://measureevaluation.cpc.unc.edu/his-strengthening-resource-center/country-profiles-1/the-democratic-republic-of-the-congo.html | extrait de recherche |
| https://www.afro.who.int/sites/default/files/2022-01/BNIS%20n%C2%B03%20-%20Janvier%202022.pdf | extrait de recherche |
| https://bsp.insp.cd/posts/lancement-officiel-du-bulletin-de-sant-publique-et-de-l-annuaire-lectronique-de-recherche-en-sant-publique-de-la-rdc | extrait de recherche |
| https://www.wearetech.africa/fr/fils/actualites/tech/rdc-centralisation-des-donnees-et-acces-au-savoir-les-enjeux-du-nouveau-portail-numerique-universitaire | lue |
| https://www.congoquotidien.com/2026/03/20/lancement-country-window-rdc-modernisation-secteur-minier/ | extrait de recherche |
| https://api.eiti.org/sites/default/files/attachments/politique_des_donnees_ouvertes_rdc.pdf | extrait de recherche |
| https://cio-mag.com/rdc-lancement-du-portail-numerique-de-la-republique/ | extrait de recherche |
| https://acleddata.com/update-log/data-update-integration-data-kivu-security-tracker-acleds-democratic-republic-congo | lue |
| https://acleddata.com/country/democratic-republic-congo | extrait de recherche |
| https://www.hrw.org/news/2023/11/09/dr-congo-system-vulnerability-kivu-security-tracker | lue |
| https://kivusecurity.org/about | **inaccessible** (404) |
| https://www.ebuteli.org/ | lue |
| https://fr.allafrica.com/stories/202612160678.html | extrait de recherche |
| https://www.congoresearchgroup.org/wp-content/uploads/2023/04/sondage-note-thematique-3-ebuteli-la-rdc-va-dans-la-mauvaise-direction.docx-1.pdf | extrait de recherche |
| https://fr.allafrica.com/stories/202610260363.html | extrait de recherche |
| https://www.data4impactproject.org/wp-content/uploads/2020/06/IHP-capacity-assessment_baseline-results_French.pdf | extrait de recherche |
| https://wiki.openstreetmap.org/wiki/FR:WikiProjet_Congo-Kinshasa | lue |
| https://osmfoundation.org/w/images/a/a0/OSM_DRC_presentation_during_2023-07_OSMF_board_meeting.pdf | **illisible** (PDF en images) ; extrait de recherche |
| https://www.eeas.europa.eu/node/462480_en | extrait de recherche |
| https://mail.ifcncodeofprinciples.poynter.org/application/public/congo-check/FEA5ED63-59D4-8E55-CCDA-F77249C81663 | extrait de recherche |
| https://pesacheck-ui.dev.codeforafrica.org/about | extrait de recherche |
| https://medium.com/code-for-africa/world-environment-day-what-were-doing-to-tell-climate-stories-in-africa-22440e3708a2 | extrait de recherche |
| https://www.africadatahub.org/ | lue (premiers 100 000 caractères) |
| https://uneca.org/node/11090 | extrait de recherche |
| https://blog.google/intl/en-africa/company-news/outreach-and-initiatives/google-helps-africa-build-an-ai-data-future-with-225m-in-support/ | extrait de recherche |
| https://techcrunch.com/2026/09/17/un-turns-to-google-to-make-its-global-data-ready-for-ai-agents/ | extrait de recherche |
| https://ghdx.healthdata.org/geography/democratic-republic-congo | extrait de recherche |
| https://nation.africa/kenya/business/kenya-open-data-initiative-has-hit-a-dead-end-says-ps-835814 | extrait de recherche |
| https://medium.com/datascience-blog/the-underplayed-outcomes-of-kenya-open-data-initiative-621f4eb9594a | extrait de recherche |
| https://www.knbs.or.ke/knbs-data/ ; https://www.knbs.or.ke/county-statistical-abstract/ | extraits de recherche |
| https://cran.r-universe.dev/knbsdata/doc/manual.pdf | extrait de recherche |
| https://microdata.nigerianstat.gov.ng/ | extrait de recherche |
| https://wazimap.com/faq ; https://github.com/OpenUpSA/wazimap ; https://github.com/OpenUpSA/youthexplorer | extraits de recherche |
| https://superweb.statssa.gov.za/webapi/home ; https://statssa.gov.za/?p=17568 | extraits de recherche |
| https://statistics.gov.rw/node/246 ; https://statistics.gov.rw/index.php/data-portals-e-gddssdds | extraits de recherche |
| https://statsbank.statsghana.gov.gh/pxweb/en/ (cité) ; https://www.statsghana.gov.gh/census-surveys/population-housing-census | extraits de recherche |
| https://ourworldindata.org/funding | lue |
| https://ourworldindata.org/faqs | lue |
| https://ourworldindata.org/history-of-our-world-in-data | lue |
| https://ourworldindata.org/coverage | lue |
| https://docs.owid.io/projects/etl/api/ | lue |
| https://ourworldindata.org/audience-survey-results ; https://ourworldindata.org/top-of-the-charts-2025 | extraits de recherche |
| https://www.gapminder.org/free-material/ ; https://www.gapminder.org/about/about-gapminder/supporters/ | extraits de recherche |
| https://help.zenodo.org/docs/github/enable-repository/ | **inaccessible** (404) |
| https://www.openaire.eu/zenodo-guide ; https://support.zenodo.org/help/en-gb/1-upload-deposit/80-what-are-the-size-limitations-of-zenodo ; https://rue-a.github.io/github-zenodo-integration/documentation | extraits de recherche |
| https://docs.github.com/en/repositories/archiving-a-github-repository/referencing-and-citing-content | extrait de recherche |
| https://datacite.org/fee-model/ | lue |
| https://www.digitalpublicgoods.net/submission-guide | lue |
| https://www.worldbank.org/en/programs/global-data-facility ; https://blogs.worldbank.org/en/opendata/the-global-data-facility--turning-data-into-impact | extraits de recherche |
| https://hewlett.org/grants/open-data-watch-for-general-operating-support-5 | extrait de recherche |
| https://www.gatesfoundation.org/about/committed-grants/2026/08/inv-104972 | extrait de recherche |
| https://www.oecd.org/en/publications/development-co-operation-profiles_04b376d7-en/william-and-flora-hewlett-foundation_6ed3e1ea-en.html | extrait de recherche |
| https://www.mozillafoundation.org/en/what-we-fund/programs/ ; https://www.mozillafoundation.org/en/blog/mozilla-announces-seven-africa-mradi-research-grantees/ | extraits de recherche |
| https://unstats.un.org/unsd/undataforum/blog/worlds-first-platform-to-track-sdg-data-financing-launched-at-unwdf/ | extrait de recherche |
| https://www.afd.fr/en/page-region-pays/democratic-republic-congo | extrait de recherche |
| https://global-gateway-forum.ec.europa.eu/news/eu-and-democratic-republic-congo-solidify-cooperation-through-global-gateway-investments-and-support-2025-10-09_en | extrait de recherche |
| https://www.icnl.org/wp-content/uploads/Democratic-Republic-of-the-Congo_law2001.pdf ; https://www.icnl.org/research/library/democratic-republic-of-the-congo_lawcongo/ | extraits de recherche |
| https://droitcongolais.info/files/211.07.01-Arrete-du-20-juillet-2001_ASBL.pdf | extrait de recherche |
| https://actualite.cd/2020/05/10/en-rdc-lautorisation-une-asbl-etrangere-dexercer-ses-activites-releve-des-prerogatives | extrait de recherche |
| https://ejustice.just.fgov.be/img_2024/pdf/2024_asbl.pdf ; https://justice.belgium.be/fr/themes_et_dossiers/societes_associations_et_fondations/associations/asbl/statuts | extraits de recherche |
| https://blog.opencollective.com/open-collective-official-statement-ocf-dissolution/ ; https://opencollective.com/opensource/updates/2024-25-board-and-strategic | extraits de recherche |
| https://fr.allafrica.com/stories/202609260093.html ; https://fr.allafrica.com/stories/202611040466.html ; https://fr.allafrica.com/stories/202604030652.html | extraits de recherche |
| Rapports internes : docs/01-etat-des-lieux/01-modeles-statistiques.md, 02-plateforme-cloudflare.md, 06-gouvernance-juridique-ux.md | lus (sections citées) |
