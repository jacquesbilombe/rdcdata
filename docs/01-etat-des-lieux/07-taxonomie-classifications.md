# 07 — Taxonomie thématique et classifications internationales

> Mission 07 de l'état des lieux de rdcdata.org, rédigée le 2026-12-28.
> Périmètre : le **« quoi »**, c'est-à-dire l'organisation des thèmes, les listes de codes et le cadre ODD. L'inventaire des sources de données relève d'une autre mission.
> Conventions :
> - **[doc]** : confirmé par une page officielle lue (URL citée) ;
> - **[réponse API]** : observé dans une réponse réelle d'une API officielle (une seule requête de métadonnées) ;
> - **[extrait]** : vu seulement dans l'extrait d'un moteur de recherche, page non ouverte, à confirmer ;
> - **[déduit]** : proposition ou déduction de l'auteur, non vérifiée ;
> - **[non vérifié]** : connaissance générale de l'auteur, non vérifiée pendant cette mission.
>
> Le tableau, le YAML et les correspondances du §3 sont **générés par un même script**, qui contrôle l'unicité des identifiants, la grammaire des slugs, le format des cibles ODD, l'usage de chaque base D1 et la couverture des 17 ODD. Les trois livrables sont donc cohérents entre eux.

---

## 1. Résumé

1. La **CSA 2.0** (Classification of Statistical Activities) est le standard international pour classer les thèmes d'un portail. Elle est adoptée par la Commission de statistique de l'ONU en 2023, et sa garde est passée de la CEE-ONU à la Division de statistique de l'ONU (UNSD). Ses domaines 1 à 5 « peuvent servir d'ossature » aux rubriques des sites des instituts nationaux [doc]. La CSA 2.1 (ajout de la sécurité alimentaire) a été soumise en mars 2026, mais son adoption n'a pas été vérifiée.
2. Proposition : une arborescence **domaine → thème → sous-thème** de **25 domaines, 158 thèmes et 528 sous-thèmes**. Chaque thème est rattaché à la CSA 2.0, à des cibles ODD et à une base D1. Chaque nœud a une **couche** : *statistique* (séries → bases D1), *connaissance* (entités, œuvres, personnes, événements → graphe aligné sur Wikidata, missions 11-12) ou *histoire* (référence historique séparée → base `histoire`). La vérification de couverture (§R10) trouve une place, avec un slug stable, à chacun des **65 domaines demandés** par le porteur : guerres mondiales, guerre froide, rébellions, philosophie, cuisine, volcans, monnaies historiques, coupures d'Internet, etc.
3. Les identifiants sont des **slugs français, ASCII et immuables**, joints par des points (`sante.maladies-transmissibles.paludisme`). Cela est compatible avec la table `theme` du rapport 01, qu'il faut étendre (libellés multilingues, CSA, statut, drapeaux).
4. Les **ODD**, la sélection du **MVP** et la **« référence historique »** sont des **collections transversales** (étiquettes), pas des branches de l'arbre.
5. **Codelists P0** (avant le MVP) : P-codes COD-AB, M49/ISO 3166-1, listes transversales SDMX (CL_SEX 2.1, CL_AGE 1.0, CL_OBS_STATUS 2.3…), liste ODD « après raffinement 2026 » (disponible en français et en Excel), paliers (tiers) du 30/03/2026, CSA 2.0, et classification de la Banque mondiale pour l'exercice 2027 (FY2027 : RDC = faible revenu, IDA).
6. **Point clé pour la RDC** : l'INS a utilisé la **NAEMA rév.1/NOPEMA rév.1** d'AFRISTAT, adaptation africaine de la CITI rév.4, pour le Recensement général des entreprises 2019 [doc]. Il faut donc charger la CITI rév.4, la NAEMA rév.1 et leurs correspondances avant de passer à la CITI rév.5.
7. **Cadre ODD de la RDC** : examens nationaux volontaires (VNR) en 2020 et 2023 ; le VNR 2026 n'est pas vérifié. La base mondiale de l'UNSD contient **11 835 observations** pour la RDC (code 180) [réponse API]. Un portail **Open SDG** existe déjà (odd-dashboard.cd, en version alpha, mis à jour pour la dernière fois le 29/07/2022, 172 indicateurs sur 248 « signalés en ligne ») [doc].
8. **Livrable (c)** : 13 bases thématiques et une base `catalogue`. Les détails très fins (DHIS2 par aire de santé, commerce au niveau SH6, événements de conflit, rasters) vont dans R2. D1 ne garde que les agrégats.
9. **Risques principaux** : licences restrictives (CIM-11 en CC BY-ND, sans traduction en lingala ou en swahili ; redistribution de l'ISO 639-3 interdite ; SH et ISO 3166 à clarifier), versions qui changent (CITI 5, SH 2028, révisions de la COFOG, de la CITE et de la CITP), et thèmes sensibles.

---

## 2. Constats détaillés

### 2.1 Cadres internationaux d'organisation thématique

#### 2.1.1 CSA 2.0 (UNSD), la référence normative

- **Adoption** : la CSA 2.0 est approuvée par le comité d'experts des classifications de l'ONU (UNCEISC) en octobre 2022, puis adoptée comme classification internationale type par la **Commission de statistique de l'ONU à sa 54ᵉ session (2023, décision 54/112 f)**. Sa garde passe du Bureau de la Conférence des statisticiens européens et de la CEE-ONU à l'UNSD. Fichiers proposés : structure en **.xlsx**, notes explicatives en .xlsx, correspondance CSA rév.1 ↔ 2.0 en .xlsx, et PDF. La page ne mentionne **ni version française ni SDMX** [doc : https://unstats.un.org/unsd/classifications/CSA2].
- **Usage prévu** : « The first five domains … can provide a backbone for alignment and standardization of topics/themes or sections on data dissemination websites of NSOs ». Le domaine 5 sert à classer des collections comme les indicateurs ODD. La classification est **analytique et non exclusive**, et le double classement est admis. Trois niveaux sont prévus : domaine, activité à 3 chiffres, et détail à 5 chiffres facultatif et extensible par les pays [doc : PDF CSA 2.0, §22-28, https://unstats.un.org/unsd/classifications/CSA2/CSA2_22Dec2023.pdf, texte extrait localement].
- **Structure** (codes et intitulés relevés dans le PDF) [doc] :

| Domaine | Activités (niveau 2) |
|---|---|
| 1 Statistiques démographiques et sociales | 101 Population · 102 Migration · 103 Travail · 104 Éducation · 105 Santé · 106 Revenu et consommation · 107 Protection sociale · 108 Établissements humains et logement · 109 Culture · 110 Emploi du temps · 199 n.c.a. |
| 2 Statistiques économiques | 201 Comptes macroéconomiques (20101 SCN, 20102 Balance des paiements, 20103 Finances publiques, 20104 Monnaie et finance, 20105 SEEA) · 202 Entreprises (20201-20205) · 203 Statistiques sectorielles (20301 Agriculture, forêt et pêche, 20302 Énergie, 20303 Mines, industrie et construction, 20304 Transports, 20305 Tourisme, 20306 Banque et assurance, 20307 Commerce) · 204 Commerce international · 205 Prix · 206 Science, technologie et innovation |
| 3 Statistiques de l'environnement | 301 Conditions et qualité de l'environnement · 302 Ressources et leur utilisation · 303 Résidus · 304 Événements dangereux et catastrophes · 305 Établissements humains et santé environnementale · 306 Protection et gestion |
| 4 Statistiques de gouvernance | 401 Non-discrimination · 402 Participation · 403 Ouverture · 404 Accès à la justice · 405 Réactivité · 406 Absence de corruption · 407 Confiance · 408 Sûreté et sécurité (40801 Criminalité et justice pénale) |
| 5 Statistiques transversales | 501 Développement durable · 502 Droits humains · 503 Genre · 504 Groupes de population particuliers · 505 Conditions de vie et pauvreté · 506 Changement climatique · 507 Statistiques régionales et de petits domaines · 508 Société de l'information et numérique · 509 Économie circulaire · 510 Économie sociale et solidaire |
| 6 Infrastructure et méthodologie statistiques | 601 Métadonnées · 602 Classifications · 603 Registres · 604 Sources (60401 Recensements de population…) · 605-610 |
| 7 Activités stratégiques et de gestion | 701-708 |

- **Précisions utiles pour l'arbre** [doc, PDF CSA 2.0] :
  - 109 Culture couvre aussi les **médias de masse, le sport et les loisirs** ;
  - 105 Santé couvre l'**espérance de vie et la mortalité infantile et juvénile** ;
  - 101 Population exclut les causes de décès ;
  - 102 Migration couvre les **réfugiés et les déplacés internes** ;
  - 204 Commerce international couvre aussi l'**aide extérieure et l'aide au développement** ;
  - 504 couvre enfants, jeunes, personnes âgées, peuples autochtones, personnes handicapées et groupes ethnoculturels.
- **Aucun domaine « histoire »** n'existe dans la CSA. Les séries historiques relèvent au mieux de 199/599 (n.c.a.). C'est une **spécificité rdcdata** [déduit].
- **CSA 2.1** : « submitted to the United Nations Statistics Commission for endorsement at its 57th session in March 2026 ». Il s'agit d'une mise à jour ciblée qui **ajoute la sécurité alimentaire et la nutrition**. La structure et la correspondance 2.0 ↔ 2.1 sont annoncées « available soon » [doc : https://unstats.un.org/unsd/classifications/CSA2/CSA21]. Le rapport de la 57ᵉ session (E/CN.3/2026/35) existe [extrait : https://digitallibrary.un.org/record/4109670], mais **l'adoption de la CSA 2.1 n'a pas été vérifiée**.

#### 2.1.2 IBGE

- Toutes les pages thématiques de l'IBGE (`ibge.gov.br/estatisticas/...`, version anglaise comprise) renvoient **HTTP 403** (défi anti-robot). Le domaine `anda.ibge.gov.br` ne résout pas. **Rien n'a été lu directement.**
- D'après les URL et les extraits [extrait], l'IBGE classe ses statistiques en **Sociais** (ex. `/estatisticas/sociais/populacao`, `/saude`, `/educacao`), **Econômicas** et **Multidomínio** (ex. `/estatisticas/multidominio/genero`, `/condicoes-de-vida-desigualdade-e-pobreza`, cette dernière comprenant le recensement 2022 sur les peuples autochtones). Le domaine **Geociências** comprend « Recursos Naturais e Meio Ambiente » [extrait : https://www.ibge.gov.br/institucional/atuacao-ibge.html]. Le rapport de gestion 2024 parle d'« áreas sociodemográfica, econômica e de multidomínio » [extrait : https://biblioteca.ibge.gov.br/visualizacao/periodicos/223/relatorio_gestao_2024.pdf].
- **Enseignement** [déduit] : l'IBGE a la même structure que les domaines 1, 2 et 5 de la CSA, avec un bloc géosciences à part. La rubrique « Multidomínio » de l'IBGE correspond au domaine 5 « transversal » de la CSA.

#### 2.1.3 INSEE

- La navigation par thème est une **liste plate de 50 thèmes**, sans second niveau [doc : https://www.insee.fr/fr/plan-du-site/navigation/theme]. Thèmes à retenir pour rdcdata : « Santé – Handicap – Dépendance », « Sécurité – Justice », « Loisirs – Culture », « Société – Vie sociale – Élections », « Égalité femmes-hommes », « Étrangers – Immigrés », « Économie sociale et solidaire », « Équipements et services à la population », « Mobilités – Déplacements – Frontaliers », « Patrimoine » (au sens du patrimoine des ménages), « Villes et quartiers ».
- Le menu principal ne montre que trois thèmes et un lien « Plus de thèmes… » [doc : https://www.insee.fr/fr/statistiques?debut=0].
- **Enseignement** [déduit] : une liste plate de 50 entrées reste lisible pour un institut mûr, mais elle ne se prête pas à un catalogue de grande ampleur appelé à grandir. On retient la hiérarchie de la CSA, mais on peut s'inspirer des **libellés composites de l'INSEE** (« A – B – C »), compréhensibles par le grand public.

#### 2.1.4 Eurostat

- Eurostat organise ses données en **9 thèmes statistiques** [doc : https://ec.europa.eu/eurostat/web/main/data/statistical-themes] :
  - statistiques générales et régionales ;
  - économie et finances ;
  - population et conditions sociales ;
  - industrie, commerce et services ;
  - agriculture, pêche et forêt ;
  - commerce international ;
  - transports ;
  - environnement et énergie ;
  - science, technologie et société numérique.
- S'y ajoutent des **sujets d'intérêt particulier** (logement, Ukraine) et des **indicateurs de politiques de l'UE** (développement durable, socle européen des droits sociaux, économie circulaire…).
- Sous « Population et conditions sociales », Eurostat sépare explicitement : Handicap ; Enfants et jeunes ; Culture ; **Sport** ; Criminalité et justice pénale ; **Violences fondées sur le genre** ; Qualité de vie ; Égalité et non-discrimination ; Compétences ; Emploi du temps.
- La base de données a aussi une branche « Cross-cutting » [doc : https://ec.europa.eu/eurostat/web/main/data/database].
- **Enseignement** [déduit] : séparer les **thèmes statistiques** des **collections de politiques publiques** (ODD, socles) confirme le choix de traiter les ODD comme une collection transversale.

#### 2.1.5 UNdata

- La page d'accueil https://data.un.org/ ne renvoie que son titre (« UN System Data Commons ») : le contenu est rendu en JavaScript. **Rien n'a été lu.** L'organisation de UNdata (par base de données et par agence source) n'est donc pas documentée ici.

#### 2.1.6 Cadres sectoriels utiles

- **Culture** : cadre de l'UNESCO pour les statistiques culturelles 2009 (FCS), avec des domaines « A – Patrimoine culturel et naturel », « B – Spectacles et célébrations »…, et des domaines connexes comme le tourisme, le sport et les loisirs. Le PDF existe en français [extrait : https://uis.unesco.org/sites/default/files/documents/unesco-framework-for-cultural-statistics-2009-fr.pdf].
- **Justice** : Classification internationale des infractions à des fins statistiques (**ICCS**) v1.0, ONUDC, mars 2015, disponible dans les six langues de l'ONU, dont le français [extrait : https://unodc.org/unodc/en/data-and-analysis/statistics/iccs.html].

#### 2.1.7 Synthèse

- Les quatre institutions et la CSA s'accordent sur un même noyau : population, social, économie, secteurs, environnement, gouvernance et transversal.
- La RDC a des besoins qu'aucun de ces modèles ne couvre en propre : **histoire**, **crises humanitaires**, **mines artisanales et traçabilité**, **commerce transfrontalier informel**, **transport fluvial**, **Kinshasa mégapole** et **peuples autochtones**. Ce sont des thèmes, voire des domaines, à part entière [déduit].

### 2.2 Spécificités congolaises vérifiées qui pèsent sur la taxonomie

- **Rumba congolaise** : inscrite en **2021** (16.COM, **décision 16.COM 8.b.8**) sur la Liste représentative du patrimoine culturel immatériel de l'humanité, au nom conjoint de la **RDC et de la République du Congo** [doc : https://ich.unesco.org/fr/RL/la-rumba-congolaise-01711]. Conséquence : le sous-thème `culture.patrimoine.patrimoine-immateriel` doit porter un attribut « pays co-titulaires ».
- **Patrimoine mondial** : cinq sites naturels (Virunga 1979, Garamba et Kahuzi-Biega 1980, Salonga 1984, Réserve de faune à okapis 1996) [extrait : https://whc.unesco.org/fr/etatsparties/CD/]. Leur statut actuel « en péril » n'a pas été vérifié.
- **Nomenclature d'activités en usage à l'INS** : le *Recensement général des entreprises 2019* (INS, Ministère du Plan, janvier 2022) utilise « les Nomenclatures d'activités et des produits des États membres d'AFRISTAT (NAEMA1 et NOPEMA1) ». Il définit la NAEMA rév.1 comme une « adaptation en Afrique subsaharienne de la 4ème révision de la [CITI] ». La saisie se fait par liste déroulante de codes NAEMA [doc : https://caid.cd/mkengela/RAPPORT-RGE.pdf, p. 6, glossaire et §1.3.4, texte extrait localement].
  - Le même rapport (tableau 7) compte **586 587 unités économiques**, dont **65,5 % dans le commerce**. Le commerce et l'informel doivent donc être des thèmes bien visibles.
  - Aucune NAEMA rév.2 alignée sur la CITI rév.5 n'a été trouvée [extrait : recherche AFRISTAT].
- **Pas de site INS accessible** : `ins.cd` ne résout pas (DNS). L'organisation thématique de l'INS (par exemple les chapitres de l'*Annuaire statistique 2020*) n'a pas pu être relevée [inaccessible ; annuaire cité via https://www.undp.org/fr/node/222216, extrait].

### 2.3 Classifications internationales : état au 2026-12-28

| Classification | Version actuelle (et suivante) | Éditeur | Licence / conditions | Français | Lisible par machine | Statut |
|---|---|---|---|---|---|---|
| **ISO 3166-1/-2** (pays, subdivisions) | ISO 3166 (édition non vérifiée) | ISO | Page ISO en **403**, conditions **non vérifiées** ; consultation sur la plateforme OBP de l'ISO ; produits de données payants [non vérifié] | Noms anglais et français dans la norme [non vérifié] | Non vérifié | inaccessible |
| **M49** (régions de l'ONU) | Liste en ligne | UNSD | Non indiquées sur la page | **Oui** (6 langues, dont le français) | Téléchargement « Full view » (format non indiqué) | [doc] RDC = **180**, COD, Afrique centrale 017 → Afrique subsaharienne 202 → Afrique 002 ; **PMA** |
| **CITI/ISIC rév.4** | 2008 | UNSD | Publication de l'ONU, « tous droits réservés » [extrait] | **Oui** : *CITI rév.4*, ST/ESA/STAT/SER.M/4/Rev.4 [extrait : https://unstats.un.org/unsd/classifications/Econ/Download/In%20Text/ISIC_Rev_4_publication_French.pdf] | SDMX `CL_ACTIVITY` (versions CITI 4 et 5) [doc : sdmx.org] | Base de la NAEMA rév.1 |
| **CITI/ISIC rév.5** | Adoptée à la 54ᵉ session de la Commission (2023) ; 22 sections, 87 divisions | UNSD | idem | Introduction et supports d'atelier en français (Addis-Abeba 2026) [extrait] | SDMX `CL_ACTIVITY` [doc] | [extrait : https://unstats.un.org/unsd/classifications/Econ/Download/In%20Text/ISIC5_Intro_11Mar2024.pdf] |
| **NAEMA rév.1 / NOPEMA rév.1** | 2009-2011 | AFRISTAT | Non vérifiées | **Natif** | PDF [extrait : https://www.afristat.org/contenu/pdf/afristat/NAEMA_NOPEMA_rev1_ajour.pdf] | **Utilisée par l'INS (RGE 2019)** [doc] |
| **CITP/ISCO-08** | 2008 ; **révision en cours** | OIT | Non vérifiées | **Oui** (CITP-08) | **Excel et CSV** (structure, index, correspondance avec la CITP-88) [extrait : https://ilostat.ilo.org/fr/methods/concepts-and%20definitions/classification-occupation/] | révision sans date publiée |
| **CITE/ISCED 2011** et **ISCED-F 2013** | 2011 / 2013 ; **révision prévue d'ici 2027** | ISU-UNESCO | Non vérifiées | ISCED-F 2013 en français [extrait] ; CITE 2011 en français [non vérifié] | Correspondances (*mappings*) par pays en tableur [extrait : https://isced.uis.unesco.org/data-mapping/] | à surveiller |
| **COICOP 2018** | 2018 (publication finalisée en 2024) | UNSD | Non vérifiées | Pas de version française de l'ONU [extrait] ; **ECOICOP v2 en français à l'INSEE** (IPC à partir de 2026, fichiers mis à jour le 04/12/2025) [extrait : https://www.insee.fr/fr/information/8675839] | SDMX `CL_COICOP_2018` 1.0 [doc] | — |
| **COFOG** | 1999, 10 divisions ; **révision** à soumettre à la Commission en **2027 ou 2028** (sources divergentes) | UNSD/FMI/OCDE | Non vérifiées | [non vérifié] | SDMX `CL_COFOG` 1.0 [doc] | [extrait : https://unstats.un.org/unsd/classifications/cofog/revision] |
| **SH 2022** → **SH 2028** | SH 2022 en vigueur ; **SH 2028 au 1er janvier 2028** (299 amendements ; 1 229 positions, 5 852 sous-positions) | OMD | **Droits de l'OMD à vérifier** | Texte anglais et français [non vérifié] | Tables de concordance SH 2022 ↔ 2028 annoncées [extrait] | [extrait : https://www.wcoomd.org/en/topics/nomenclature/instrument-and-tools/hs-nomenclature-2028-edition.aspx] |
| **CTCI rév.4** / **BEC rév.5** | 2006 / 2016 [non vérifié] | UNSD | — | [non vérifié] | [non vérifié] | page UNSD en 403 |
| **CPC 2.1** → **CPC 3.0** | CPC 3.0 « opérationnelle » ; structure adoptée en 2024 et notes en 2025 [extrait] | UNSD | — | [non vérifié] | [non vérifié] | [extrait : https://unstats.un.org/unsd/classifications/Econ/Download/In%20Text/CPC_Ver_3.0_Introduction.pdf] |
| **CIM-11 / ICD-11** | En vigueur (édition annuelle) | OMS | **CC BY-ND 3.0 IGO** [doc] ; le PDF de licence interdit de « modify, adapt, translate » sans permission ; les **correspondances (*mappings*) demandent un accord écrit séparé** [extrait] | Version française [non vérifié : fiche OMS 2026 en 404] | API REST avec inscription ; tableurs [extrait] | [doc : https://icd.who.int/docs/icd-api/license] |
| **FAO** : CPC élargie à l'agriculture ; FCL | La CPC 2.1 élargie **remplace la FCL** dans FAOSTAT ; la FCL est **dépréciée** et ne sert qu'en interne (correspondance CPC/SH) ; ICC 1.1 en cours | FAO | Bases FAO en **CC BY 4.0** depuis le 01/07/2024 (sauf mention contraire) [extrait : https://www.fao.org/contact-us/terms/db-terms-of-use] | PDF du recensement mondial de l'agriculture (WCA) en français [doc] | Plateforme **Caliper** : CSV, JSON-LD, RDF [extrait] | [doc : https://www.fao.org/statistics/methods-and-standards/agriculture/en ; https://www.fao.org/statistics/caliper/classifications/fcl/en] |
| **Classification de la Banque mondiale** | **FY2027** (sur la base du RNB 2025) | Banque mondiale | Non indiquées sur la page | Non | **XLSX** (courant et historique) | [doc] seuils : faible ≤ 1 175 $, intermédiaire inférieur 1 176-4 635 $, intermédiaire supérieur 4 636-14 375 $, élevé > 14 375 $ ; **RDC = faible revenu, IDA, Afrique subsaharienne** |
| **Listes transversales SDMX** | CL_SEX 2.1 · CL_AGE 1.0 · CL_DEG_URB 1.0 · CL_FREQ 2.1 · CL_OBS_STATUS 2.3 · CL_CONF_STATUS 1.4 · CL_UNIT_MULT 1.1 · CL_DECIMALS 1.0 · CL_TIME_FORMAT 1.0 · CL_CIVIL_STATUS 1.0 · CL_CURRENCY 1.0 · CL_ACTIVITY 1.3 · CL_COFOG 1.0 · CL_OCCUPATION 1.0… | Initiative SDMX | — | Non | **SDMX-ML** dans le registre mondial SDMX (https://registry.sdmx.org) ; Word/Excel sur sdmx.org | [doc : https://sdmx.org/sdmx_cdcl/] |
| **ODD** : cadre et paliers | Cadre « après raffinement 2026 » (E/CN.3/2026/12) ; **251 indicateurs listés, 234 uniques** ; paliers au **30/03/2026** : 165 palier I, 61 palier II, 8 multi-paliers | IAEG-SDGs / UNSD | — | **Oui** (PDF et Excel en français) | **Excel** (liste et paliers) ; API des séries ODD | [doc] |
| **CSA 2.0** | 2023 (2.1 soumise en 2026) | UNSD | — | Non indiqué | **XLSX** | [doc] |
| **ISO 639-3** (langues) | Tables du **15/10/2026** | SIL (autorité d'enregistrement) | Intégration autorisée avec attribution, **sans modification et sans permettre de redistribuer la liste** | — | Fichiers **TSV UTF-8** et DDL SQL | [doc : https://iso639-3.sil.org/code_tables/download_tables] |
| **ICCS** (infractions) | v1.0, 2015 | ONUDC | — | **Oui** | [non vérifié] | [extrait] |

Remarques :
- **DEGURBA (`CL_DEG_URB`) ≠ milieu urbain/rural national.** La liste SDMX porte sur le « degré d'urbanisation » harmonisé. Les enquêtes congolaises (EDS, MICS, ECVM) utilisent une dichotomie urbain/rural fondée sur des définitions nationales [déduit]. Le guide des structures de données ODD (DSD) utilise un concept `URBANISATION` / `CL_URBANISATION` distinct [extrait : https://unstats.un.org/sdgs/files/SDG-DSD-Guidelines.pdf].
- **Aucune nomenclature congolaise d'activités propre** n'a été trouvée ; l'INS utilise la NAEMA rév.1 [doc, RGE 2019].

### 2.4 Cadre ODD de la RDC

#### 2.4.1 Cadre mondial

- La liste officielle est la version « après raffinement 2026 » (57ᵉ session, E/CN.3/2026/12, annexe I). La dernière revue d'ensemble date de 2025 (E/CN.3/2025/6, annexe II). Elle compte **251 indicateurs listés, dont 234 uniques** : 13 indicateurs sont répétés sous plusieurs cibles. La numérotation est `objectif.cible.indicateur` (ex. `8.4.1`) et les indicateurs répétés s'écrivent `1.5.1/11.5.1/13.1.1`. Formats : **PDF et Excel, en 6 langues, dont le français** [doc : https://unstats.un.org/sdgs/indicators/indicators-list/].
- **Paliers au 30 mars 2026** : **165 au palier I, 61 au palier II, 8 multi-paliers**, aucun au palier III. Fichier .xlsx disponible [doc : https://unstats.un.org/sdgs/iaeg-sdgs/tier-classification].
- **Conséquence** [déduit] : **les cibles** (169, fixées par l'Assemblée générale) sont plus stables que les **indicateurs**, qui sont révisés chaque année et refondus tous les 5 ans. rdcdata doit donc rattacher ses thèmes **aux cibles**, et ses agrégats **aux indicateurs et aux codes de séries UNSD**, avec une date de version.

#### 2.4.2 Rapports nationaux volontaires (VNR) et contextualisation

- **VNR 2020** : premier VNR de la RDC, présenté au Forum politique de haut niveau (FPHN) de juillet 2020, préparé par le Ministère du Plan et l'Observatoire congolais du développement durable [extrait : https://planipolis.iiep.unesco.org/sites/default/files/ressources/congo_dr_vnr_2020.pdf, connexion interrompue ; l'URL d'origine https://sustainabledevelopment.un.org/content/documents/26296VNR_2020_DRC_Report_French.pdf redirige vers la page d'accueil de sdgs.un.org].
- **VNR 2023** : présenté en juillet 2023 ; il porte sur les **ODD 6, 7, 9, 11 et 17**. Ses messages clés jugent que le pays n'est « pas sur une bonne trajectoire » [extrait : ACP https://acp.cd/economie/rdc-presentation-a-lonu-du-rapport-de-lexamen-national-volontaire-des-odd/ ; documents hlpf.un.org en **403**].
- **VNR 2026** : une page du PNUD (« Rapport d'Examen National Volontaire 2026 », 12/07/2026) est apparue pour une requête sur la RDC, mais **la page est en 403** et le pays concerné (RDC ou République du Congo) **n'est pas vérifié**.
- **Contextualisation (2016)** : un paquet prioritaire de **38 cibles et 58 indicateurs**, sur 105 cibles soumises à la priorisation, a été intégré au PNSD 2017-2021. Kinshasa, dernière entité localisée en 2018, a retenu **37 cibles et 62 indicateurs** [extrait : https://www.undp.org/fr/node/221711 ; https://www.undp.org/fr/node/221626]. Ces chiffres sont à confirmer dans le rapport national (https://res.cloudinary.com/dvmrtjjay/image/upload/v1710309647/RapportNationalContextualisationPriorisationRDC_ozkbux.pdf, non ouvert).

#### 2.4.3 Base mondiale de l'UNSD

- Une seule requête de métadonnées a été faite : `GET https://unstats.un.org/sdgapi/v1/sdg/Series/Data?areaCode=180&pageSize=1`, qui renvoie **`totalElements: 11835`** [réponse API, 2026-12-28]. C'est l'**ordre de grandeur : environ 12 000 observations ODD pour la RDC**, toutes séries, désagrégations et années confondues.
- La réponse pèse environ 4,4 Mo malgré `pageSize=1`, car elle contient les listes de codes des attributs. **Il ne faut pas boucler sur cette API depuis un Worker** [déduit].
- Le nombre d'**indicateurs distincts** couverts n'a pas été mesuré : il faudrait plusieurs requêtes, ce que les règles de la mission excluent.

#### 2.4.4 Structure d'un portail national ODD : Open SDG

- **Open SDG** est une plateforme libre et gratuite (« open source, free-to-reuse »), multilingue (clés de traduction), qui peut héberger des pages hors ODD [doc : https://open-sdg.readthedocs.io/en/latest/].
- **Deux dépôts Git** : un **dépôt de données** (données et métadonnées) et un **dépôt du site** (présentation, pages, menus), chacun avec son propre historique [doc : https://open-sdg.readthedocs.io/en/latest/glossary/].
- Le dépôt de données de départ contient `data/`, `meta/`, `indicator-config/`, `translations/`, `config_data.yml` et `metadata_schema.yml`, sous **licence MIT** [doc : https://github.com/open-sdg/open-sdg-data-starter]. Il contient un exemple `data/indicator_1-1-1.csv` [doc]. Le modèle `indicator_<cible avec tirets>.csv` en est [déduit].
- **Format CSV** [doc : https://open-sdg.readthedocs.io/en/latest/data-format/] :
  - `Year` en première colonne, `Value` en dernière, `GeoCode` en avant-dernière si présent ;
  - les colonnes de désagrégation sont placées entre les deux ;
  - **une cellule vide signifie « total »**, et la ligne entièrement vide forme la série principale ;
  - la colonne `Units` est facultative.
- **Usage** : **45 mises en œuvre actives**, dont **27 pays** et 7 pays africains [doc : https://open-sdg.org/community].
- **La RDC a déjà une instance** : **https://odd-dashboard.cd/** [doc] :
  - mention « ALPHA » et « Dashboard en développement » ;
  - porteurs : École de santé publique de l'Université de Kinshasa et **OCDD**, avec l'appui du projet SDGCap du Karolinska Institutet ;
  - langues : français et anglais ;
  - **données mises à jour pour la dernière fois le 29/07/2022**.
  - Page d'état : **248 indicateurs, dont 172 « signalés en ligne » (69 %) et 76 « explorer les sources » (31 %)**. Les objectifs les moins couverts sont l'ODD 11 (33 %), l'ODD 13 (25 %), l'ODD 16 (42 %) et l'ODD 1 (46 %) [doc : https://odd-dashboard.cd/reporting-status/].

### 2.5 Contraintes D1 à respecter (rappel du rapport 02)

- Ces contraintes sont tirées de `docs/01-etat-des-lieux/02-plateforme-cloudflare.md`, §2.1, d'après https://developers.cloudflare.com/d1/platform/limits/ :
  - **10 Go par base, non extensible** ;
  - **une base = un seul fil d'exécution** (environ 1 000 requêtes/s à 1 ms) ;
  - **aucune jointure entre bases** ;
  - résultat limité à 50 Mo ;
  - 100 paramètres liés par requête ;
  - pas d'emplacement en Afrique.
- Le rapport 01 prévoit déjà une base `catalogue` et des bases thématiques (`population`, `sante`, `economie`, `education`, `histoire`), avec une table `theme(id, parent_id, ordre, libelle, base_d1)` dont l'identifiant est pointé (`population.structure`) [doc interne, §R2-R3].
- Le **prototype** utilise d'autres noms : `rdcdata-population`, `rdcdata-health`, `rdcdata-economy` (fichier `wrangler.jsonc`). Il place l'espérance de vie, la mortalité infantile et juvénile et la mortalité maternelle dans `health` (fichier `etl/rdcdata_etl/config.py`).

---

## 3. Recommandations pour rdcdata.org

### R1. Adopter l'arborescence rdcdata v0.1.0 (livrable a)

**Principes** (justification entre parenthèses) :

1. **Trois niveaux** : domaine → thème → sous-thème. C'est la profondeur de la CSA 2.0, dont le niveau 3 est extensible (CSA §23-24 [doc]). Un **agrégat** (tableau SIDRA, rapport 01) est rattaché à **un seul thème principal**, qui détermine sa base D1, et à **N thèmes secondaires** sous forme d'étiquettes. La CSA est non exclusive (CSA §28 [doc]), mais le stockage a besoin d'un rattachement unique [déduit].
2. **Alignement sur la CSA** : chaque domaine et chaque thème porte un ou plusieurs codes CSA 2.0 (colonne « CSA »). Cela permet de produire une vue « CSA » pour les échanges SDMX et la comparaison internationale.
3. **Domaines propres à la RDC**, au-delà de la CSA : `crises`, `mines`, `histoire`, `culture` (religion, langues et sport y sont des thèmes), `migrations` (diaspora comprise), `habitat` (Kinshasa est un thème) et `pensee` (philosophie, lettres et oralité, en couche connaissance uniquement). Ces choix sont justifiés au §2.1.7 et au §2.2.
4. **Drapeaux** :
   - `mvp` : thème déjà alimenté par le prototype ;
   - `sensible` : règles éditoriales renforcées (R8) ;
   - `reference_historique` : données séparées des indicateurs actuels, conformément au cadrage du projet.
5. **Trois couches** (attribut `nature`, hérité du domaine sauf mention) :
   - **statistique** : séries chiffrées ; observations dans la base D1 indiquée ;
   - **connaissance** : entités, œuvres, personnes, lieux et événements ; modèle de type graphe aligné sur Wikidata, défini par les missions 11 et 12 ; **pas de base D1** (`base_d1: null`) ;
   - **histoire** : référence historique, séries et faits datés d'avant la période actuelle, **obligatoirement dans la base `histoire`** et marqués `reference_historique`. Le script de contrôle bloque toute autre configuration.
   - Un même thème peut combiner plusieurs couches. Exemples : `culture.musique` combine le statistique (industrie musicale) et la connaissance (artistes, genres) ; `gouvernance.conflits-violences` combine le statistique (événements agrégés) et la connaissance (événements nommés).
6. **Arbre complet publié, interface sobre** : le catalogue et l'API `/v1/themes` exposent tout l'arbre (statut `prevu` ou `actif`). L'interface n'affiche par défaut que les nœuds qui ont au moins un agrégat publié. C'est le moyen d'éviter un portail rempli de rubriques vides [déduit].

**Volume** : 25 domaines, 158 thèmes, 528 sous-thèmes, soit 711 identifiants. Répartition des thèmes par couche : 126 *statistique*, 15 *statistique + connaissance*, 6 *connaissance* seule, 11 *histoire* (dont 10 aussi *connaissance*). Contrôles passés : unicité des identifiants, slugs conformes, cibles ODD bien formées, chaque base utilisée, chaque ODD de 1 à 17 couvert par au moins un thème.

**Tableau de l'arborescence** (niveaux 1 et 2 ; les sous-thèmes sont donnés par leur slug, et leurs libellés FR/EN figurent dans le YAML qui suit). Colonne « Nature » : `stat` = statistique, `conn` = connaissance, `hist` = histoire. Base « — (graphe) » = pas de séries D1 :

| Domaine (slug) | Thème : id | Libellé FR | Libellé EN | Sous-thèmes (slugs) | Nature | CSA 2.0 | Cibles ODD | Base D1 | Drap. |
|---|---|---|---|---|---|---|---|---|---|
| **Territoire et géographie** / *Territory and geography* (`territoire`) | | | | | stat | 507, 608 | | `environnement` | |
| | `territoire.decoupage-administratif` | Découpage administratif | Administrative divisions | provinces, villes-territoires, secteurs-chefferies, zones-sante, historique-decoupages | stat | 507, 608 | 17.18 | `catalogue` | M |
| | `territoire.geographie-physique` | Géographie physique | Physical geography | relief, hydrographie, zones-climatiques, sols-geologie | stat | 301 | 6.5, 15.4 | `environnement` |  |
| | `territoire.occupation-sols` | Occupation et usage des sols | Land cover and land use | couverture-terrestre, foncier, degradation-terres | stat | 302 | 15.1, 15.3, 1.4, 5.a | `environnement` |  |
| | `territoire.cartographie` | Cartographie | Cartography | cartes-reference, cartes-anciennes, imagerie-teledetection, geodesie-referentiels | conn | 608 | — | — (graphe) |  |
| | `territoire.localites-toponymie` | Localités et toponymie | Settlements and place names | localites, toponymie, equipements-geolocalises | stat+conn | 507, 608 | 11.3 | `environnement` |  |
| **Population et démographie** / *Population and demography* (`population`) | | | | | stat | 101 | | `population` | |
| | `population.effectifs` | Effectifs et estimations | Population size and estimates | recensements, estimations-projections, densite-repartition, grilles-population | stat | 101, 60401 | 17.19 | `population` | M |
| | `population.structure` | Structure de la population | Population structure | age-sexe, milieu-residence, menages-familles, etat-matrimonial | stat | 101 | 17.18, 17.19 | `population` | M |
| | `population.natalite-fecondite` | Natalité et fécondité | Births and fertility | naissances, fecondite, fecondite-adolescentes | stat | 101 | 3.7 | `population` | M |
| | `population.mortalite` | Décès et tables de mortalité | Deaths and life tables | deces, tables-mortalite | stat | 101 | 17.19 | `population` |  |
| | `population.etat-civil` | État civil et identité | Civil registration and legal identity | enregistrement-naissances, enregistrement-deces, identite-juridique | stat | 101, 60405 | 16.9, 17.19 | `population` |  |
| **Migrations, déplacements et diaspora** / *Migration, displacement and diaspora* (`migrations`) | | | | | stat | 102 | | `population` | |
| | `migrations.migrations-internes` | Migrations internes | Internal migration | exode-rural, migrations-interprovinciales, mobilite-saisonniere | stat | 102 | 10.7 | `population` |  |
| | `migrations.deplacements-forces` | Déplacements forcés | Forced displacement | deplaces-internes, retournes, refugies-accueillis, refugies-congolais | stat | 102, 504 | 10.7, 16.1 | `population` | S |
| | `migrations.migrations-internationales` | Migrations internationales | International migration | population-etrangere, emigration, flux-frontaliers | stat | 102 | 10.7 | `population` |  |
| | `migrations.diaspora` | Diaspora congolaise | Congolese diaspora | diaspora-effectifs, transferts-fonds, diaspora-engagement | stat | 102 | 10.c, 17.3 | `population` |  |
| **Santé** / *Health* (`sante`) | | | | | stat | 105 | | `sante` | |
| | `sante.etat-sante` | État de santé, mortalité et causes de décès | Health status, mortality and causes of death | esperance-vie, mortalite-infanto-juvenile, causes-deces, morbidite, sante-mentale, traumatismes | stat | 105 | 3.2, 3.4, 3.6, 3.9 | `sante` | M |
| | `sante.maladies-transmissibles` | Maladies transmissibles | Communicable diseases | paludisme, vih-sida, tuberculose, maladies-epidemiques, maladies-tropicales-negligees | stat | 105 | 3.3 | `sante` | M |
| | `sante.maladies-non-transmissibles` | Maladies non transmissibles | Non-communicable diseases | mnt-principales, drepanocytose, facteurs-risque | stat | 105 | 3.4, 3.5, 3.a | `sante` |  |
| | `sante.sante-reproductive` | Santé maternelle, néonatale et reproductive | Maternal, newborn and reproductive health | mortalite-maternelle, soins-prenatals-accouchement, planification-familiale, sante-neonatale | stat | 105 | 3.1, 3.2, 3.7, 5.6 | `sante` | M |
| | `sante.sante-enfant-nutrition` | Santé de l'enfant et nutrition | Child health and nutrition | vaccination, malnutrition, alimentation-nourrisson, carences-micronutriments | stat | 105 | 2.2, 3.2, 3.b | `sante` | M |
| | `sante.systeme-sante` | Système de santé | Health system | etablissements-sante, personnel-sante, medicaments, medecine-traditionnelle, utilisation-services, couverture-sante-universelle | stat | 105 | 3.8, 3.c, 3.d | `sante` |  |
| | `sante.financement-sante` | Financement de la santé | Health financing | depenses-sante, paiements-directs, assurance-maladie | stat | 105, 20103 | 3.8, 1.a | `sante` |  |
| **Éducation et formation** / *Education and training* (`education`) | | | | | stat | 104 | | `education` | |
| | `education.acces-participation` | Accès et participation | Access and participation | prescolaire, primaire, secondaire, superieur-universitaire, enfants-hors-ecole | stat | 104 | 4.1, 4.2, 4.3, 4.5 | `education` |  |
| | `education.parcours-resultats` | Parcours et résultats | Progression and outcomes | achevement, redoublement-abandon, examens-nationaux, acquis-apprentissage | stat | 104 | 4.1 | `education` |  |
| | `education.formation-technique` | Formation technique et professionnelle | Technical and vocational training | etfp, formation-continue | stat | 104 | 4.3, 4.4 | `education` |  |
| | `education.alphabetisation-competences` | Alphabétisation et compétences | Literacy and skills | alphabetisation, competences-numeriques, langues-enseignement | stat | 104 | 4.4, 4.6 | `education` |  |
| | `education.ressources-education` | Ressources de l'éducation | Education resources | etablissements-scolaires, enseignants, infrastructures-scolaires, financement-education, reseaux-scolaires | stat | 104 | 4.a, 4.c, 1.a | `education` |  |
| **Travail et emploi** / *Labour and employment* (`travail`) | | | | | stat | 103 | | `social` | |
| | `travail.population-active` | Population active | Labour force | activite, emploi, chomage-sous-emploi, jeunes-neet | stat | 103 | 8.5, 8.6 | `social` |  |
| | `travail.emploi-informel` | Emploi informel | Informal employment | taux-informalite, unites-informelles, statut-emploi | stat | 103, 20204 | 8.3 | `social` |  |
| | `travail.remunerations-conditions` | Rémunérations et conditions de travail | Earnings and working conditions | salaires, salaire-minimum, duree-travail, securite-travail | stat | 103 | 8.5, 8.8, 10.4 | `social` |  |
| | `travail.travail-enfants-force` | Travail des enfants et travail forcé | Child and forced labour | travail-enfants, travail-force | stat | 103, 504 | 8.7 | `social` | S |
| | `travail.emploi-public` | Emploi public | Public employment | effectifs-fonction-publique, masse-salariale | stat | 103, 20103 | 16.7 | `social` |  |
| **Conditions de vie, pauvreté et protection sociale** / *Living conditions, poverty and social protection* (`conditions-vie`) | | | | | stat | 505 | | `social` | |
| | `conditions-vie.pauvrete` | Pauvreté | Poverty | pauvrete-monetaire, pauvrete-multidimensionnelle, seuils-pauvrete | stat | 505 | 1.1, 1.2 | `social` | M |
| | `conditions-vie.inegalites` | Inégalités | Inequality | inegalites-revenus, inegalites-territoriales, indices-developpement | stat | 505 | 10.1, 10.2 | `social` |  |
| | `conditions-vie.consommation-menages` | Revenus et consommation des ménages | Household income and consumption | depenses-menages, revenus-menages, biens-equipements | stat | 106 | 1.1, 10.1 | `social` |  |
| | `conditions-vie.protection-sociale` | Protection sociale | Social protection | securite-sociale, transferts-sociaux, action-sociale | stat | 107 | 1.3 | `social` |  |
| | `conditions-vie.emploi-du-temps` | Emploi du temps | Time use | travail-non-remunere, corvees-eau-bois | stat | 110 | 5.4 | `social` |  |
| | `conditions-vie.bien-etre` | Bien-être et perceptions | Well-being and perceptions | satisfaction-vie, perceptions-menages | stat | 505 | 16.6, 16.7 | `social` |  |
| **Logement, urbanisme et services de base** / *Housing, urban development and basic services* (`habitat`) | | | | | stat | 108 | | `social` | |
| | `habitat.logement` | Logement | Housing | parc-logements, statut-occupation, surpeuplement, materiaux-construction | stat | 108 | 11.1, 1.4 | `social` |  |
| | `habitat.urbanisation` | Urbanisation et villes | Urbanisation and cities | croissance-urbaine, grandes-villes, quartiers-precaires, planification-urbaine | stat | 108, 507 | 11.1, 11.3, 11.7 | `social` |  |
| | `habitat.kinshasa` | Kinshasa mégapole | Kinshasa megacity | kinshasa-population, kinshasa-communes, kinshasa-mobilite, kinshasa-erosions-inondations | stat | 108, 507 | 11.1, 11.2, 11.5, 11.6 | `social` |  |
| | `habitat.eau-potable` | Eau potable | Drinking water | acces-eau, qualite-eau, reseau-distribution | stat | 305 | 6.1, 1.4 | `social` |  |
| | `habitat.assainissement-hygiene` | Assainissement et hygiène | Sanitation and hygiene | assainissement, defecation-air-libre, hygiene-mains, wash-etablissements | stat | 305 | 6.2, 6.3 | `social` |  |
| | `habitat.dechets` | Déchets et salubrité | Waste and sanitation services | dechets-menagers, dechets-dangereux | stat | 303, 305 | 11.6, 12.4, 12.5 | `social` |  |
| | `habitat.acces-services` | Accès aux services de base | Access to basic services | distance-services, equipements-collectifs | stat | 108, 505 | 1.4, 9.1 | `social` |  |
| **Genre et groupes de population** / *Gender and population groups* (`groupes`) | | | | | stat | 503, 504 | | `population` | |
| | `groupes.genre` | Égalité femmes-hommes | Gender equality | autonomisation-economique, participation-decision, violences-basees-genre, mariage-enfants | stat | 503 | 5.1, 5.2, 5.5, 5.a, 5.c | `population` | S |
| | `groupes.enfance` | Enfance | Children | protection-enfance, enfants-situation-rue, enfants-groupes-armes, petite-enfance | stat | 504 | 16.2, 4.2, 8.7 | `population` | S |
| | `groupes.jeunesse` | Jeunesse | Youth | jeunes-profil, jeunes-insertion, jeunes-participation | stat | 504 | 8.6, 4.4 | `population` |  |
| | `groupes.handicap` | Handicap | Disability | prevalence-handicap, handicap-acces | stat | 504 | 4.5, 8.5, 11.2, 16.7 | `population` |  |
| | `groupes.personnes-agees` | Personnes âgées | Older persons | vieillissement, aines-protection | stat | 504 | 1.3 | `population` |  |
| | `groupes.peuples-autochtones` | Peuples autochtones | Indigenous peoples | autochtones-conditions-vie, autochtones-droits-fonciers | stat | 504, 502 | 1.4, 2.3, 4.5 | `population` | S |
| **Culture, patrimoine, langues, religion et sport** / *Culture, heritage, languages, religion and sport* (`culture`) | | | | | stat | 109 | | `culture` | |
| | `culture.patrimoine` | Patrimoine culturel et naturel | Cultural and natural heritage | patrimoine-immateriel, patrimoine-mondial, monuments-sites, architecture-patrimoine-bati, archives-bibliotheques | stat+conn | 109 | 11.4 | `culture` |  |
| | `culture.musees-collections` | Musées et collections | Museums and collections | musees, restitution-biens-culturels | stat+conn | 109 | 11.4 | `culture` |  |
| | `culture.langues` | Langues | Languages | langues-officielle-nationales, diversite-linguistique, usages-linguistiques | stat+conn | 109 | 4.5 | `culture` |  |
| | `culture.arts-industries-culturelles` | Arts et industries culturelles | Arts and cultural industries | theatre-danse, cinema-audiovisuel, arts-visuels-artisanat, livre-edition, mode-design, emploi-culturel | stat+conn | 109 | 8.3, 8.9 | `culture` |  |
| | `culture.musique` | Musique | Music | rumba-genres, artistes-orchestres, industrie-musicale, instruments-traditionnels | stat+conn | 109 | 11.4, 8.3 | `culture` |  |
| | `culture.cuisine-alimentation` | Cuisine et traditions alimentaires | Cuisine and food traditions | plats-traditions-culinaires, produits-locaux, habitudes-alimentaires | stat+conn | 109, 106 | 11.4, 2.1 | `culture` |  |
| | `culture.traditions` | Cultures et traditions | Cultures and traditions | rites-ceremonies, fetes-calendrier, jeux-traditionnels, habillement-parure | conn | 109 | 11.4 | — (graphe) |  |
| | `culture.pratiques-culturelles` | Pratiques culturelles et loisirs | Cultural participation and leisure | participation-culturelle, festivals-evenements | stat | 109, 110 | 11.7 | `culture` |  |
| | `culture.religion` | Religion et convictions | Religion and beliefs | appartenance-religieuse, confessions-organisations, confessions-services-sociaux, spiritualites-traditionnelles, histoire-religieuse | stat+conn | 109, 401 | 16.b | `culture` | S |
| | `culture.sport` | Sport | Sport | pratique-sportive, competitions-resultats, infrastructures-sportives, federations-athletes | stat+conn | 109 | 3.4, 11.7 | `culture` |  |
| **Gouvernance, justice, sécurité et droits humains** / *Governance, justice, security and human rights* (`gouvernance`) | | | | | stat | 4, 502 | | `gouvernance` | |
| | `gouvernance.gouvernements-dirigeants` | Gouvernements et dirigeants | Governments and leaders | chefs-etat, gouvernements-ministres, gouverneurs-provinces, autorites-coutumieres, constitutions-textes, symboles-nationaux | conn | 402, 405 | 16.6, 16.7 | — (graphe) |  |
| | `gouvernance.institutions-elections` | Institutions et participation politique | Institutions and political participation | elections, representation, societe-civile | stat+conn | 402 | 16.7, 5.5 | `gouvernance` |  |
| | `gouvernance.administration-decentralisation` | Administration publique et décentralisation | Public administration and decentralisation | decentralisation, services-publics | stat | 405 | 16.6, 16.7 | `gouvernance` |  |
| | `gouvernance.justice` | Justice | Justice | juridictions, detention, acces-justice, justice-coutumiere | stat | 404, 40801 | 16.3 | `gouvernance` |  |
| | `gouvernance.securite-criminalite` | Sécurité et criminalité | Safety and crime | infractions, victimation, homicides | stat | 408, 40801 | 16.1, 16.3, 16.4 | `gouvernance` |  |
| | `gouvernance.conflits-violences` | Conflits armés et violences | Armed conflict and violence | evenements-conflits, zones-affectees, ddr, restes-explosifs | stat+conn | 408 | 16.1 | `gouvernance` | S |
| | `gouvernance.droits-humains` | Droits humains | Human rights | violations-documentees, libertes-fondamentales, institutions-droits-humains, memoire-justice-transitionnelle | stat | 502, 401 | 16.10, 16.a, 16.b | `gouvernance` | S |
| | `gouvernance.defense-securite` | Défense et forces de sécurité | Defence and security forces | forces-armees, police-nationale, depenses-defense, armes-legeres | stat+conn | 408, 20103 | 16.1, 16.4, 16.a | `gouvernance` | S |
| | `gouvernance.relations-internationales` | Relations internationales | International relations | diplomatie, traites-accords, organisations-internationales, operations-paix | stat+conn | 599 | 16.8, 17.16 | `gouvernance` |  |
| | `gouvernance.corruption-transparence` | Corruption et transparence | Corruption and transparency | corruption-experience, acces-information | stat | 406, 403 | 16.5, 16.10 | `gouvernance` |  |
| **Crises, risques et action humanitaire** / *Crises, risks and humanitarian action* (`crises`) | | | | | stat | 304 | | `gouvernance` | |
| | `crises.besoins-humanitaires` | Besoins humanitaires | Humanitarian needs | personnes-dans-besoin, acces-humanitaire | stat | 304, 505 | 1.5 | `gouvernance` | S |
| | `crises.reponse-humanitaire` | Réponse humanitaire | Humanitarian response | financements-humanitaires, presence-operationnelle, personnes-assistees | stat | 304 | 1.5, 17.2 | `gouvernance` |  |
| | `crises.catastrophes` | Catastrophes et aléas | Disasters and hazards | inondations-glissements, volcans-seismes, aleas-climatiques, pertes-dommages | stat+conn | 304 | 1.5, 11.5, 13.1 | `gouvernance` |  |
| | `crises.urgences-sanitaires` | Urgences sanitaires | Health emergencies | riposte-epidemies, preparation-urgences | stat | 304, 105 | 3.d | `gouvernance` |  |
| | `crises.reduction-risques` | Réduction des risques de catastrophe | Disaster risk reduction | alerte-precoce, strategies-rrc | stat | 304, 306 | 1.5, 11.b, 13.1 | `gouvernance` |  |
| **Économie, prix et entreprises** / *Economy, prices and business* (`economie`) | | | | | stat | 2 | | `economie` | |
| | `economie.comptes-nationaux` | Comptes nationaux | National accounts | pib-croissance, valeur-ajoutee-branches, comptes-provinciaux, demande-finale | stat | 20101 | 8.1, 8.2, 9.2 | `economie` | M |
| | `economie.prix` | Prix | Prices | ipc, prix-marches, prix-carburants, prix-production | stat | 205 | 2.c | `economie` | M |
| | `economie.entreprises` | Entreprises | Businesses | demographie-entreprises, structure-entreprises, climat-affaires, pme-entrepreneuriat | stat | 202 | 8.3, 9.3 | `economie` |  |
| | `economie.industrie-construction` | Industrie et construction | Industry and construction | production-manufacturiere, agro-industrie, ciment-materiaux, construction-btp | stat | 20303 | 9.2, 9.4 | `economie` |  |
| | `economie.commerce-interieur` | Commerce intérieur et services | Domestic trade and services | commerce-gros-detail, commerce-informel, marches-urbains-ruraux, services-marchands | stat | 20307 | 8.3 | `economie` |  |
| | `economie.tourisme` | Tourisme | Tourism | arrivees-touristes, hebergement-touristique, ecotourisme | stat | 20305 | 8.9 | `economie` |  |
| | `economie.economie-sociale` | Économie sociale et solidaire | Social and solidarity economy | cooperatives, mutuelles-associations | stat | 510 | 8.3 | `economie` |  |
| **Finances publiques, monnaie et aide extérieure** / *Public finance, money and external assistance* (`finances`) | | | | | stat | 201 | | `economie` | |
| | `finances.budget-etat` | Budget de l'État | Government budget | recettes-publiques, depenses-publiques, execution-budgetaire, finances-provinciales | stat | 20103 | 16.6, 17.1 | `economie` |  |
| | `finances.fiscalite` | Fiscalité | Taxation | impots-taxes, pression-fiscale, fiscalite-locale | stat | 20103 | 17.1 | `economie` |  |
| | `finances.dette-publique` | Dette publique | Public debt | dette-exterieure, dette-interieure, service-dette | stat | 20103 | 17.4 | `economie` |  |
| | `finances.monnaie-change` | Monnaie, crédit et change | Money, credit and exchange rates | taux-change, agregats-monetaires, politique-monetaire, dollarisation | stat | 20104 | 8.10 | `economie` |  |
| | `finances.banques-inclusion` | Banques et inclusion financière | Banking and financial inclusion | secteur-bancaire, microfinance, monnaie-electronique, assurances | stat | 20306 | 8.10, 5.a | `economie` |  |
| | `finances.balance-paiements` | Balance des paiements | Balance of payments | compte-courant, reserves-change, investissements-directs | stat | 20102 | 17.3, 17.4 | `economie` |  |
| | `finances.aide-exterieure` | Aide au développement et coopération | Development assistance and cooperation | apd-recue, apd-secteurs, projets-partenaires, cooperation-sud-sud | stat | 204 | 17.2, 17.3, 17.9 | `economie` |  |
| **Commerce extérieur et intégration régionale** / *International trade and regional integration* (`echanges`) | | | | | stat | 204 | | `commerce` | |
| | `echanges.commerce-biens` | Commerce de marchandises | Trade in goods | exportations, importations, partenaires-commerciaux, termes-echange | stat | 204 | 17.10, 17.11 | `commerce` |  |
| | `echanges.commerce-services` | Commerce de services | Trade in services | services-exportes, services-importes | stat | 204, 20102 | 17.11 | `commerce` |  |
| | `echanges.commerce-transfrontalier-informel` | Commerce transfrontalier informel | Informal cross-border trade | flux-informels, acteurs-ctfi | stat | 204 | 17.11 | `commerce` |  |
| | `echanges.integration-regionale` | Intégration régionale | Regional integration | communautes-economiques, zlecaf | stat | 204 | 17.10, 17.12 | `commerce` |  |
| | `echanges.douanes-facilitation` | Douanes et facilitation des échanges | Customs and trade facilitation | delais-couts-dedouanement, tarifs-douaniers | stat | 204 | 17.10 | `commerce` |  |
| **Agriculture, élevage, pêche, forêt et alimentation** / *Agriculture, livestock, fisheries, forestry and food* (`agriculture`) | | | | | stat | 20301 | | `agriculture` | |
| | `agriculture.cultures` | Production végétale | Crop production | cultures-vivrieres, cultures-rente, maraichage, superficies-rendements, ravageurs-maladies-cultures | stat | 20301 | 2.3, 2.4 | `agriculture` |  |
| | `agriculture.elevage` | Élevage | Livestock | cheptel, produits-animaux, sante-animale | stat | 20301 | 2.3, 2.5 | `agriculture` |  |
| | `agriculture.peche-aquaculture` | Pêche et aquaculture | Fisheries and aquaculture | peche-continentale, peche-maritime, aquaculture | stat | 20301 | 14.4, 14.b, 2.3 | `agriculture` |  |
| | `agriculture.produits-forestiers` | Forêts et produits forestiers | Forestry and forest products | bois-oeuvre, bois-energie-production, pfnl | stat | 20301 | 15.2 | `agriculture` |  |
| | `agriculture.structures-agricoles` | Structures et moyens de production | Agricultural structures and inputs | exploitations-agricoles, foncier-agricole, intrants-mecanisation, encadrement-credit | stat | 20301, 60402 | 2.3, 2.a, 5.a | `agriculture` |  |
| | `agriculture.securite-alimentaire` | Sécurité alimentaire et nutrition | Food security and nutrition | insecurite-alimentaire-aigue, insecurite-alimentaire-chronique, bilans-alimentaires | stat | 20301, 505 | 2.1, 2.2 | `agriculture` |  |
| | `agriculture.commercialisation-agricole` | Commercialisation agricole | Agricultural marketing | prix-producteurs, pertes-apres-recolte | stat | 20301, 205 | 2.c, 12.3 | `agriculture` |  |
| **Mines et hydrocarbures** / *Mining and hydrocarbons* (`mines`) | | | | | stat | 20303 | | `ressources` | |
| | `mines.production-miniere` | Production minière | Mineral production | cuivre, cobalt, or, diamant, etain-tantale-tungstene, lithium-mineraux-critiques | stat | 20303 | 8.2, 12.2 | `ressources` |  |
| | `mines.exportations-minieres` | Exportations et valeur des minerais | Mineral exports and value | exportations-minerais, cours-metaux | stat | 20303, 204 | 17.11 | `ressources` |  |
| | `mines.exploitation-artisanale` | Exploitation minière artisanale | Artisanal and small-scale mining | sites-artisanaux, creuseurs, cooperatives-minieres, zones-exploitation-artisanale | stat | 20303, 103 | 8.3, 8.7, 8.8 | `ressources` | S |
| | `mines.titres-cadastre` | Titres et cadastre minier | Mining rights and cadastre | titres-miniers, entreprises-projets-miniers | stat | 20303 | 16.6 | `ressources` |  |
| | `mines.recettes-transparence` | Recettes minières et transparence | Mining revenue and transparency | recettes-minieres, itie, beneficiaires-effectifs, redevance-partage | stat | 20303, 20103, 403 | 17.1, 16.5, 16.6 | `ressources` |  |
| | `mines.tracabilite-diligence` | Traçabilité et devoir de diligence | Traceability and due diligence | minerais-conflits, qualification-sites, travail-enfants-mines | stat | 20303, 408 | 12.6, 16.4 | `ressources` | S |
| | `mines.hydrocarbures` | Hydrocarbures | Hydrocarbons | petrole-brut, gaz-methane-kivu, blocs-petroliers | stat | 20302, 20303 | 7.2, 12.c | `ressources` |  |
| | `mines.impacts-miniers` | Impacts environnementaux et sociaux des mines | Environmental and social impacts of mining | pollution-miniere, reinstallations | stat | 20303, 302 | 12.4, 6.3, 15.1 | `ressources` | S |
| **Énergie** / *Energy* (`energie`) | | | | | stat | 20302 | | `ressources` | |
| | `energie.electricite` | Électricité | Electricity | production-electrique, capacite-installee, inga, reseau-electrique, mini-reseaux | stat | 20302 | 7.1, 7.2 | `ressources` |  |
| | `energie.acces-energie` | Accès à l'énergie | Energy access | acces-electricite, cuisson-propre, solaire-hors-reseau | stat | 20302, 505 | 7.1 | `ressources` | M |
| | `energie.biomasse` | Biomasse et bois-énergie | Biomass energy | consommation-bois-energie, filieres-charbon-bois | stat | 20302 | 7.1, 15.2 | `ressources` |  |
| | `energie.produits-petroliers` | Produits pétroliers | Petroleum products | consommation-carburants, importations-produits-petroliers | stat | 20302 | 7.3, 12.c | `ressources` |  |
| | `energie.renouvelables-efficacite` | Énergies renouvelables et efficacité | Renewables and efficiency | part-renouvelables, potentiel-hydroelectrique, intensite-energetique | stat | 20302 | 7.2, 7.3, 7.b | `ressources` |  |
| | `energie.bilan-energetique` | Bilan énergétique | Energy balance | bilan-national, comptes-energie | stat | 20302, 20105 | 7.2, 7.3 | `ressources` |  |
| **Transports et infrastructures** / *Transport and infrastructure* (`transports`) | | | | | stat | 20304 | | `infrastructures` | |
| | `transports.fluvial-lacustre` | Transport fluvial et lacustre | Inland waterway transport | voies-navigables, ports-fluviaux, flotte-fluviale, securite-fluviale | stat | 20304 | 9.1 | `infrastructures` |  |
| | `transports.maritime-ports` | Transport maritime et ports | Maritime transport and seaports | ports-maritimes, trafic-maritime | stat | 20304 | 9.1 | `infrastructures` |  |
| | `transports.routier` | Transport routier | Road transport | reseau-routier, parc-vehicules, securite-routiere, accessibilite-rurale | stat | 20304 | 9.1, 3.6, 11.2 | `infrastructures` |  |
| | `transports.ferroviaire` | Transport ferroviaire | Rail transport | reseau-ferre, trafic-ferroviaire | stat | 20304 | 9.1 | `infrastructures` |  |
| | `transports.aerien` | Transport aérien | Air transport | aeroports, trafic-aerien, securite-aerienne | stat | 20304 | 9.1 | `infrastructures` |  |
| | `transports.corridors-logistique` | Corridors et logistique | Corridors and logistics | corridors, temps-couts-transport, entreposage | stat | 20304 | 9.1, 17.10 | `infrastructures` |  |
| | `transports.transport-urbain` | Transport urbain | Urban transport | transport-collectif, mobilite-quotidienne | stat | 20304, 108 | 11.2 | `infrastructures` |  |
| | `transports.grands-projets` | Grands projets d'infrastructure | Major infrastructure projects | projets-infrastructures, investissements-infrastructures | stat | 20304, 20303 | 9.1, 9.a | `infrastructures` |  |
| **Numérique, télécommunications et médias** / *Digital, telecommunications and media* (`numerique`) | | | | | stat | 508 | | `infrastructures` | |
| | `numerique.telecommunications` | Télécommunications | Telecommunications | telephonie-mobile, internet, couverture-reseaux, infrastructures-telecom, tarifs-telecom, coupures-internet | stat | 508 | 9.c, 17.6 | `infrastructures` |  |
| | `numerique.usages-numeriques` | Usages numériques | Digital use | tic-menages-individus, tic-entreprises, fracture-numerique | stat | 508 | 17.8, 5.b, 4.4 | `infrastructures` |  |
| | `numerique.economie-numerique` | Économie et administration numériques | Digital economy and e-government | e-administration, commerce-electronique, cybersecurite | stat | 508 | 16.6, 16.9, 9.c | `infrastructures` |  |
| | `numerique.medias` | Médias | Media | radio-television, presse-ecrite, medias-en-ligne, securite-journalistes | stat | 508, 109 | 16.10 | `infrastructures` |  |
| | `numerique.postes` | Postes | Postal services | reseau-postal, adressage | stat | 508 | 9.1 | `infrastructures` |  |
| **Science, technologie et innovation** / *Science, technology and innovation* (`science`) | | | | | stat | 206 | | `education` | |
| | `science.recherche-developpement` | Recherche et développement | Research and development | depenses-rd, chercheurs, institutions-recherche | stat | 206 | 9.5 | `education` |  |
| | `science.production-scientifique` | Production scientifique | Scientific output | publications-scientifiques, cooperation-scientifique | stat | 206 | 9.5, 17.6 | `education` |  |
| | `science.innovation-propriete` | Innovation et propriété intellectuelle | Innovation and intellectual property | brevets-marques, innovation-entreprises, startups-incubateurs | stat | 206 | 9.b | `education` |  |
| | `science.savoirs-techniques` | Savoirs et techniques traditionnels | Traditional knowledge and techniques | metallurgie-ancienne, pharmacopee, architecture-vernaculaire, techniques-fluviales, techniques-agricoles-anciennes | hist+conn | 206, 109 | — | `histoire` | H |
| | `science.histoire-sciences` | Histoire des sciences et des techniques | History of science and technology | institutions-historiques, jalons-scientifiques | hist+conn | 206 | — | `histoire` | H |
| | `science.formation-scientifique` | Formation scientifique | Science education | diplomes-stim, femmes-sciences | stat | 206, 104 | 4.3, 9.5 | `education` |  |
| **Environnement, climat et biodiversité** / *Environment, climate and biodiversity* (`environnement`) | | | | | stat | 3, 506 | | `environnement` | |
| | `environnement.forets` | Forêts et couvert forestier | Forests and forest cover | couverture-forestiere, deforestation, degradation-forestiere, restauration | stat | 302 | 15.1, 15.2 | `environnement` |  |
| | `environnement.biodiversite` | Biodiversité | Biodiversity | especes-menacees, especes-emblematiques, aires-protegees, braconnage-commerce-faune | stat+conn | 302, 306 | 15.1, 15.5, 15.7 | `environnement` |  |
| | `environnement.bassin-congo` | Bassin du Congo et tourbières | Congo Basin and peatlands | tourbieres, carbone-forestier, services-ecosystemiques | stat | 302, 506 | 13.2, 15.1 | `environnement` |  |
| | `environnement.ressources-eau` | Ressources en eau | Water resources | hydrologie, grands-lacs, qualite-eaux-surface, prelevements-eau | stat | 302 | 6.4, 6.5, 6.6 | `environnement` |  |
| | `environnement.climat` | Climat et changement climatique | Climate and climate change | temperatures-precipitations, emissions-ges, vulnerabilite-adaptation, finance-climat | stat | 301, 506 | 13.1, 13.2, 13.a | `environnement` |  |
| | `environnement.pollution-qualite` | Pollution et qualité de l'environnement | Pollution and environmental quality | qualite-air, pollution-eaux-sols, produits-chimiques-mercure | stat | 301, 303 | 11.6, 3.9, 12.4 | `environnement` |  |
| | `environnement.gestion-environnement` | Gestion et protection de l'environnement | Environmental management and protection | evaluations-environnementales, depenses-environnement, engagements-internationaux | stat | 306 | 15.9, 13.2 | `environnement` |  |
| | `environnement.comptabilite-environnementale` | Comptabilité environnementale | Environmental-economic accounting | comptes-seea, comptes-ecosystemes | stat | 20105 | 15.9, 17.19 | `environnement` |  |
| **Pensée, lettres et savoirs** / *Thought, letters and knowledge* (`pensee`) | | | | | conn | 109 | | — (graphe) | |
| | `pensee.philosophie` | Philosophie et pensée | Philosophy and thought | philosophie-africaine, penseurs-oeuvres, courants-idees | conn | 109 | 4.7 | — (graphe) |  |
| | `pensee.litterature-oralite` | Littérature et traditions orales | Literature and oral traditions | oralite, litterature-ecrite, auteurs-oeuvres | conn | 109 | 4.7, 11.4 | — (graphe) |  |
| | `pensee.pensee-politique` | Pensée politique et sociale | Political and social thought | mouvements-idees-politiques, discours-textes-fondateurs | conn | 402 | 16.7 | — (graphe) |  |
| **Histoire et références historiques** / *History and historical references* (`histoire`) | | | | | hist+conn | 199, 599 | | `histoire` | |
| | `histoire.peuples-origines` | Histoire des peuples et origines | History of peoples and origins | peuplement-ancien, expansions-bantoues, migrations-historiques, aires-culturelles | hist+conn | 109 | — | `histoire` | HS |
| | `histoire.royaumes-etats` | Royaumes et États précoloniaux | Precolonial kingdoms and polities | royaume-kongo, royaumes-luba-lunda, royaume-kuba, autres-entites-precoloniales | hist+conn | 109 | — | `histoire` | H |
| | `histoire.traites` | Esclavage et traites | Slavery and slave trades | traite-atlantique, traites-orientales, esclavage-afrique-centrale, abolitions-memoire | hist+conn | 502 | — | `histoire` | HS |
| | `histoire.conflits-guerres` | Conflits et guerres | Conflicts and wars | guerres-precoloniales, conquete-resistances, guerres-mondiales, guerre-froide, guerres-1996-2003, rebellions-secessions, conflits-depuis-2003 | hist+conn | 408 | — | `histoire` | HS |
| | `histoire.periode-coloniale` | Période coloniale (1885-1960) | Colonial period (1885-1960) | etat-independant-congo, congo-belge, administration-coloniale, statistiques-coloniales, mouvements-anticoloniaux | hist+conn | 199 | — | `histoire` | HS |
| | `histoire.independance-apres` | Indépendance et après (depuis 1960) | Independence and after (since 1960) | premiere-republique, zaire, transitions-institutions, changements-regime, elections-historiques | hist+conn | 199 | — | `histoire` | HS |
| | `histoire.economie-historique` | Économie et monnaies historiques | Historical economy and currencies | commerce-precolonial, monnaies-historiques, inflation-historique, economie-coloniale, histoire-miniere-industrielle | hist+conn | 199 | — | `histoire` | H |
| | `histoire.epidemies-fleaux` | Épidémies, famines et fléaux | Epidemics, famines and scourges | epidemies-historiques, famines-crises-alimentaires, histoire-medecine | hist+conn | 199, 105 | — | `histoire` | H |
| | `histoire.series-historiques` | Séries statistiques historiques | Historical statistical series | recensements-historiques, annuaires-anciens, decoupages-historiques, toponymie-historique | hist | 60401, 60405 | 17.19 | `histoire` | H |
| **Système statistique et métadonnées** / *Statistical system and metadata* (`statistique`) | | | | | stat | 6, 7 | | `catalogue` | |
| | `statistique.operations-statistiques` | Opérations statistiques | Statistical operations | recensements-operations, enquetes-menages, enquetes-entreprises, sources-administratives | stat | 604 | 17.18, 17.19 | `catalogue` |  |
| | `statistique.nomenclatures` | Nomenclatures et classifications | Classifications | listes-codes, correspondances | stat | 602 | 17.18 | `catalogue` |  |
| | `statistique.capacite-statistique` | Capacité statistique | Statistical capacity | indicateurs-capacite, strategie-statistique, financement-statistique | stat | 702, 708 | 17.18, 17.19 | `catalogue` |  |
| | `statistique.qualite-diffusion` | Qualité et diffusion | Quality and dissemination | calendrier-diffusion, qualite-metadonnees | stat | 703, 610 | 17.18 | `catalogue` |  |

**Bloc YAML prêt à intégrer** (`catalogue/themes.yml`, à placer à côté des `licences.yml`, `unites.yml`… du rapport 01, §R6) :

```yaml
# themes.yml — arborescence thématique rdcdata v0.1.0 (mission 07, 2026-12-28)
# id d'un nœud = slugs joints par des points (ex. sante.maladies-transmissibles.paludisme).
# Les slugs sont immuables une fois publiés ; un nœud retiré reçoit statut: obsolete + remplace_par.
# base_d1 d'un thème = celle du domaine sauf surcharge ; csa = codes CSA 2.0 ; odd = cibles ODD.
# nature : statistique (séries -> D1) | connaissance (entités -> graphe Wikidata, missions 11-12) | histoire (référence historique -> base histoire).
# nature et base_d1 d'un thème héritent du domaine sauf mention ; base_d1: null = pas de séries (graphe uniquement).
version: "0.1.0"
domaines:
  - slug: territoire
    libelles: {fr: "Territoire et géographie", en: "Territory and geography"}
    meta: {nature: [statistique], base_d1: environnement, csa: ["507", "608"]}
    themes:
      - slug: decoupage-administratif
        libelles: {fr: "Découpage administratif", en: "Administrative divisions"}
        meta: {base_d1: catalogue, csa: ["507", "608"], odd: ["17.18"], drapeaux: [mvp]}
        sous_themes:
          - {slug: provinces, fr: "Provinces", en: "Provinces"}
          - {slug: villes-territoires, fr: "Villes et territoires", en: "Cities and territories"}
          - {slug: secteurs-chefferies, fr: "Secteurs et chefferies", en: "Sectors and chiefdoms"}
          - {slug: zones-sante, fr: "Zones et aires de santé", en: "Health zones and health areas"}
          - {slug: historique-decoupages, fr: "Historique des découpages", en: "Boundary change history"}
      - slug: geographie-physique
        libelles: {fr: "Géographie physique", en: "Physical geography"}
        meta: {csa: ["301"], odd: ["6.5", "15.4"]}
        sous_themes:
          - {slug: relief, fr: "Relief et altitude", en: "Relief and elevation"}
          - {slug: hydrographie, fr: "Fleuves, lacs et bassins versants", en: "Rivers, lakes and watersheds"}
          - {slug: zones-climatiques, fr: "Zones climatiques", en: "Climate zones"}
          - {slug: sols-geologie, fr: "Sols et géologie", en: "Soils and geology"}
      - slug: occupation-sols
        libelles: {fr: "Occupation et usage des sols", en: "Land cover and land use"}
        meta: {csa: ["302"], odd: ["15.1", "15.3", "1.4", "5.a"]}
        sous_themes:
          - {slug: couverture-terrestre, fr: "Couverture terrestre", en: "Land cover"}
          - {slug: foncier, fr: "Foncier et cadastre", en: "Land tenure and cadastre"}
          - {slug: degradation-terres, fr: "Dégradation des terres", en: "Land degradation"}
      - slug: cartographie
        libelles: {fr: "Cartographie", en: "Cartography"}
        meta: {nature: [connaissance], base_d1: null, csa: ["608"], odd: []}
        sous_themes:
          - {slug: cartes-reference, fr: "Cartes de référence et atlas", en: "Reference maps and atlases"}
          - {slug: cartes-anciennes, fr: "Cartes anciennes et historiques", en: "Old and historical maps"}
          - {slug: imagerie-teledetection, fr: "Imagerie et télédétection", en: "Imagery and remote sensing"}
          - {slug: geodesie-referentiels, fr: "Géodésie et référentiels", en: "Geodesy and reference systems"}
      - slug: localites-toponymie
        libelles: {fr: "Localités et toponymie", en: "Settlements and place names"}
        meta: {nature: [statistique, connaissance], csa: ["507", "608"], odd: ["11.3"]}
        sous_themes:
          - {slug: localites, fr: "Villages et localités", en: "Villages and settlements"}
          - {slug: toponymie, fr: "Noms de lieux", en: "Place names"}
          - {slug: equipements-geolocalises, fr: "Équipements géolocalisés", en: "Geolocated facilities"}
  - slug: population
    libelles: {fr: "Population et démographie", en: "Population and demography"}
    meta: {nature: [statistique], base_d1: population, csa: ["101"]}
    themes:
      - slug: effectifs
        libelles: {fr: "Effectifs et estimations", en: "Population size and estimates"}
        meta: {csa: ["101", "60401"], odd: ["17.19"], drapeaux: [mvp]}
        sous_themes:
          - {slug: recensements, fr: "Recensements", en: "Censuses"}
          - {slug: estimations-projections, fr: "Estimations et projections", en: "Estimates and projections"}
          - {slug: densite-repartition, fr: "Densité et répartition spatiale", en: "Density and spatial distribution"}
          - {slug: grilles-population, fr: "Grilles de population maillées", en: "Gridded population"}
      - slug: structure
        libelles: {fr: "Structure de la population", en: "Population structure"}
        meta: {csa: ["101"], odd: ["17.18", "17.19"], drapeaux: [mvp]}
        sous_themes:
          - {slug: age-sexe, fr: "Âge et sexe", en: "Age and sex"}
          - {slug: milieu-residence, fr: "Milieu de résidence (urbain/rural)", en: "Urban/rural residence"}
          - {slug: menages-familles, fr: "Ménages et familles", en: "Households and families"}
          - {slug: etat-matrimonial, fr: "État matrimonial et nuptialité", en: "Marital status and nuptiality"}
      - slug: natalite-fecondite
        libelles: {fr: "Natalité et fécondité", en: "Births and fertility"}
        meta: {csa: ["101"], odd: ["3.7"], drapeaux: [mvp]}
        sous_themes:
          - {slug: naissances, fr: "Naissances", en: "Births"}
          - {slug: fecondite, fr: "Fécondité", en: "Fertility"}
          - {slug: fecondite-adolescentes, fr: "Fécondité des adolescentes", en: "Adolescent fertility"}
      - slug: mortalite
        libelles: {fr: "Décès et tables de mortalité", en: "Deaths and life tables"}
        meta: {csa: ["101"], odd: ["17.19"]}
        sous_themes:
          - {slug: deces, fr: "Décès et taux bruts de mortalité", en: "Deaths and crude death rates"}
          - {slug: tables-mortalite, fr: "Tables de mortalité", en: "Life tables"}
      - slug: etat-civil
        libelles: {fr: "État civil et identité", en: "Civil registration and legal identity"}
        meta: {csa: ["101", "60405"], odd: ["16.9", "17.19"]}
        sous_themes:
          - {slug: enregistrement-naissances, fr: "Enregistrement des naissances", en: "Birth registration"}
          - {slug: enregistrement-deces, fr: "Enregistrement des décès", en: "Death registration"}
          - {slug: identite-juridique, fr: "Identité juridique et pièces d'identité", en: "Legal identity and ID documents"}
  - slug: migrations
    libelles: {fr: "Migrations, déplacements et diaspora", en: "Migration, displacement and diaspora"}
    meta: {nature: [statistique], base_d1: population, csa: ["102"]}
    themes:
      - slug: migrations-internes
        libelles: {fr: "Migrations internes", en: "Internal migration"}
        meta: {csa: ["102"], odd: ["10.7"]}
        sous_themes:
          - {slug: exode-rural, fr: "Migrations rurales-urbaines", en: "Rural-urban migration"}
          - {slug: migrations-interprovinciales, fr: "Migrations entre provinces", en: "Inter-provincial migration"}
          - {slug: mobilite-saisonniere, fr: "Mobilité saisonnière et minière", en: "Seasonal and mining mobility"}
      - slug: deplacements-forces
        libelles: {fr: "Déplacements forcés", en: "Forced displacement"}
        meta: {csa: ["102", "504"], odd: ["10.7", "16.1"], drapeaux: [sensible]}
        sous_themes:
          - {slug: deplaces-internes, fr: "Personnes déplacées internes", en: "Internally displaced persons"}
          - {slug: retournes, fr: "Retournés", en: "Returnees"}
          - {slug: refugies-accueillis, fr: "Réfugiés et demandeurs d'asile en RDC", en: "Refugees and asylum seekers in the DRC"}
          - {slug: refugies-congolais, fr: "Réfugiés congolais à l'étranger", en: "Congolese refugees abroad"}
      - slug: migrations-internationales
        libelles: {fr: "Migrations internationales", en: "International migration"}
        meta: {csa: ["102"], odd: ["10.7"]}
        sous_themes:
          - {slug: population-etrangere, fr: "Population étrangère et immigrée", en: "Foreign and immigrant population"}
          - {slug: emigration, fr: "Émigration", en: "Emigration"}
          - {slug: flux-frontaliers, fr: "Flux aux frontières", en: "Border flows"}
      - slug: diaspora
        libelles: {fr: "Diaspora congolaise", en: "Congolese diaspora"}
        meta: {csa: ["102"], odd: ["10.c", "17.3"]}
        sous_themes:
          - {slug: diaspora-effectifs, fr: "Effectifs et pays de résidence", en: "Size and countries of residence"}
          - {slug: transferts-fonds, fr: "Transferts de fonds des migrants", en: "Migrant remittances"}
          - {slug: diaspora-engagement, fr: "Engagement et investissement de la diaspora", en: "Diaspora engagement and investment"}
  - slug: sante
    libelles: {fr: "Santé", en: "Health"}
    meta: {nature: [statistique], base_d1: sante, csa: ["105"]}
    themes:
      - slug: etat-sante
        libelles: {fr: "État de santé, mortalité et causes de décès", en: "Health status, mortality and causes of death"}
        meta: {csa: ["105"], odd: ["3.2", "3.4", "3.6", "3.9"], drapeaux: [mvp]}
        sous_themes:
          - {slug: esperance-vie, fr: "Espérance de vie", en: "Life expectancy"}
          - {slug: mortalite-infanto-juvenile, fr: "Mortalité infantile et infanto-juvénile", en: "Infant and under-five mortality"}
          - {slug: causes-deces, fr: "Causes de décès", en: "Causes of death"}
          - {slug: morbidite, fr: "Morbidité", en: "Morbidity"}
          - {slug: sante-mentale, fr: "Santé mentale", en: "Mental health"}
          - {slug: traumatismes, fr: "Traumatismes et accidents", en: "Injuries and accidents"}
      - slug: maladies-transmissibles
        libelles: {fr: "Maladies transmissibles", en: "Communicable diseases"}
        meta: {csa: ["105"], odd: ["3.3"], drapeaux: [mvp]}
        sous_themes:
          - {slug: paludisme, fr: "Paludisme", en: "Malaria"}
          - {slug: vih-sida, fr: "VIH/sida", en: "HIV/AIDS"}
          - {slug: tuberculose, fr: "Tuberculose", en: "Tuberculosis"}
          - {slug: maladies-epidemiques, fr: "Maladies épidémiques (Ebola, mpox, choléra, rougeole…)", en: "Epidemic diseases (Ebola, mpox, cholera, measles…)"}
          - {slug: maladies-tropicales-negligees, fr: "Maladies tropicales négligées", en: "Neglected tropical diseases"}
      - slug: maladies-non-transmissibles
        libelles: {fr: "Maladies non transmissibles", en: "Non-communicable diseases"}
        meta: {csa: ["105"], odd: ["3.4", "3.5", "3.a"]}
        sous_themes:
          - {slug: mnt-principales, fr: "Maladies cardiovasculaires, diabète, cancers", en: "Cardiovascular disease, diabetes, cancers"}
          - {slug: drepanocytose, fr: "Drépanocytose", en: "Sickle cell disease"}
          - {slug: facteurs-risque, fr: "Tabac, alcool et facteurs de risque", en: "Tobacco, alcohol and risk factors"}
      - slug: sante-reproductive
        libelles: {fr: "Santé maternelle, néonatale et reproductive", en: "Maternal, newborn and reproductive health"}
        meta: {csa: ["105"], odd: ["3.1", "3.2", "3.7", "5.6"], drapeaux: [mvp]}
        sous_themes:
          - {slug: mortalite-maternelle, fr: "Mortalité maternelle", en: "Maternal mortality"}
          - {slug: soins-prenatals-accouchement, fr: "Soins prénatals et accouchement assisté", en: "Antenatal care and skilled birth attendance"}
          - {slug: planification-familiale, fr: "Planification familiale", en: "Family planning"}
          - {slug: sante-neonatale, fr: "Santé néonatale", en: "Newborn health"}
      - slug: sante-enfant-nutrition
        libelles: {fr: "Santé de l'enfant et nutrition", en: "Child health and nutrition"}
        meta: {csa: ["105"], odd: ["2.2", "3.2", "3.b"], drapeaux: [mvp]}
        sous_themes:
          - {slug: vaccination, fr: "Vaccination", en: "Immunization"}
          - {slug: malnutrition, fr: "Retard de croissance, émaciation, surpoids", en: "Stunting, wasting, overweight"}
          - {slug: alimentation-nourrisson, fr: "Allaitement et alimentation du nourrisson", en: "Breastfeeding and infant feeding"}
          - {slug: carences-micronutriments, fr: "Carences en micronutriments et anémie", en: "Micronutrient deficiencies and anaemia"}
      - slug: systeme-sante
        libelles: {fr: "Système de santé", en: "Health system"}
        meta: {csa: ["105"], odd: ["3.8", "3.c", "3.d"]}
        sous_themes:
          - {slug: etablissements-sante, fr: "Établissements de santé", en: "Health facilities"}
          - {slug: personnel-sante, fr: "Personnel de santé", en: "Health workforce"}
          - {slug: medicaments, fr: "Médicaments et produits de santé", en: "Medicines and health products"}
          - {slug: medecine-traditionnelle, fr: "Médecine traditionnelle et tradipraticiens", en: "Traditional medicine and healers"}
          - {slug: utilisation-services, fr: "Utilisation des services", en: "Service utilization"}
          - {slug: couverture-sante-universelle, fr: "Couverture sanitaire universelle", en: "Universal health coverage"}
      - slug: financement-sante
        libelles: {fr: "Financement de la santé", en: "Health financing"}
        meta: {csa: ["105", "20103"], odd: ["3.8", "1.a"]}
        sous_themes:
          - {slug: depenses-sante, fr: "Dépenses de santé", en: "Health expenditure"}
          - {slug: paiements-directs, fr: "Paiements directs des ménages", en: "Out-of-pocket payments"}
          - {slug: assurance-maladie, fr: "Assurance et mutuelles de santé", en: "Health insurance and mutual schemes"}
  - slug: education
    libelles: {fr: "Éducation et formation", en: "Education and training"}
    meta: {nature: [statistique], base_d1: education, csa: ["104"]}
    themes:
      - slug: acces-participation
        libelles: {fr: "Accès et participation", en: "Access and participation"}
        meta: {csa: ["104"], odd: ["4.1", "4.2", "4.3", "4.5"]}
        sous_themes:
          - {slug: prescolaire, fr: "Préscolaire", en: "Pre-primary"}
          - {slug: primaire, fr: "Primaire", en: "Primary"}
          - {slug: secondaire, fr: "Secondaire", en: "Secondary"}
          - {slug: superieur-universitaire, fr: "Enseignement supérieur et universitaire", en: "Higher education"}
          - {slug: enfants-hors-ecole, fr: "Enfants non scolarisés", en: "Out-of-school children"}
      - slug: parcours-resultats
        libelles: {fr: "Parcours et résultats", en: "Progression and outcomes"}
        meta: {csa: ["104"], odd: ["4.1"]}
        sous_themes:
          - {slug: achevement, fr: "Achèvement", en: "Completion"}
          - {slug: redoublement-abandon, fr: "Redoublement et abandon", en: "Repetition and dropout"}
          - {slug: examens-nationaux, fr: "Examens nationaux", en: "National examinations"}
          - {slug: acquis-apprentissage, fr: "Acquis d'apprentissage", en: "Learning outcomes"}
      - slug: formation-technique
        libelles: {fr: "Formation technique et professionnelle", en: "Technical and vocational training"}
        meta: {csa: ["104"], odd: ["4.3", "4.4"]}
        sous_themes:
          - {slug: etfp, fr: "Enseignement technique et professionnel", en: "TVET enrolment"}
          - {slug: formation-continue, fr: "Formation continue et apprentissage", en: "Continuing training and apprenticeship"}
      - slug: alphabetisation-competences
        libelles: {fr: "Alphabétisation et compétences", en: "Literacy and skills"}
        meta: {csa: ["104"], odd: ["4.4", "4.6"]}
        sous_themes:
          - {slug: alphabetisation, fr: "Alphabétisation", en: "Literacy"}
          - {slug: competences-numeriques, fr: "Compétences numériques", en: "Digital skills"}
          - {slug: langues-enseignement, fr: "Langues d'enseignement", en: "Languages of instruction"}
      - slug: ressources-education
        libelles: {fr: "Ressources de l'éducation", en: "Education resources"}
        meta: {csa: ["104"], odd: ["4.a", "4.c", "1.a"]}
        sous_themes:
          - {slug: etablissements-scolaires, fr: "Établissements scolaires", en: "Schools"}
          - {slug: enseignants, fr: "Enseignants", en: "Teachers"}
          - {slug: infrastructures-scolaires, fr: "Infrastructures scolaires (eau, électricité, sanitaires)", en: "School infrastructure (water, power, toilets)"}
          - {slug: financement-education, fr: "Gratuité et financement de l'éducation", en: "Free education and education financing"}
          - {slug: reseaux-scolaires, fr: "Réseaux d'écoles (publiques, conventionnées, privées)", en: "School networks (public, faith-managed, private)"}
  - slug: travail
    libelles: {fr: "Travail et emploi", en: "Labour and employment"}
    meta: {nature: [statistique], base_d1: social, csa: ["103"]}
    themes:
      - slug: population-active
        libelles: {fr: "Population active", en: "Labour force"}
        meta: {csa: ["103"], odd: ["8.5", "8.6"]}
        sous_themes:
          - {slug: activite, fr: "Activité", en: "Labour force participation"}
          - {slug: emploi, fr: "Emploi", en: "Employment"}
          - {slug: chomage-sous-emploi, fr: "Chômage et sous-emploi", en: "Unemployment and underemployment"}
          - {slug: jeunes-neet, fr: "Jeunes ni en emploi ni en formation", en: "Youth not in employment, education or training"}
      - slug: emploi-informel
        libelles: {fr: "Emploi informel", en: "Informal employment"}
        meta: {csa: ["103", "20204"], odd: ["8.3"]}
        sous_themes:
          - {slug: taux-informalite, fr: "Emploi informel", en: "Informal employment rate"}
          - {slug: unites-informelles, fr: "Unités de production informelles", en: "Informal production units"}
          - {slug: statut-emploi, fr: "Statut dans l'emploi", en: "Status in employment"}
      - slug: remunerations-conditions
        libelles: {fr: "Rémunérations et conditions de travail", en: "Earnings and working conditions"}
        meta: {csa: ["103"], odd: ["8.5", "8.8", "10.4"]}
        sous_themes:
          - {slug: salaires, fr: "Salaires et revenus du travail", en: "Wages and labour income"}
          - {slug: salaire-minimum, fr: "Salaire minimum", en: "Minimum wage"}
          - {slug: duree-travail, fr: "Durée du travail", en: "Working time"}
          - {slug: securite-travail, fr: "Santé et sécurité au travail", en: "Occupational safety and health"}
      - slug: travail-enfants-force
        libelles: {fr: "Travail des enfants et travail forcé", en: "Child and forced labour"}
        meta: {csa: ["103", "504"], odd: ["8.7"], drapeaux: [sensible]}
        sous_themes:
          - {slug: travail-enfants, fr: "Travail des enfants", en: "Child labour"}
          - {slug: travail-force, fr: "Travail forcé", en: "Forced labour"}
      - slug: emploi-public
        libelles: {fr: "Emploi public", en: "Public employment"}
        meta: {csa: ["103", "20103"], odd: ["16.7"]}
        sous_themes:
          - {slug: effectifs-fonction-publique, fr: "Effectifs de la fonction publique", en: "Civil service headcount"}
          - {slug: masse-salariale, fr: "Masse salariale publique", en: "Public wage bill"}
  - slug: conditions-vie
    libelles: {fr: "Conditions de vie, pauvreté et protection sociale", en: "Living conditions, poverty and social protection"}
    meta: {nature: [statistique], base_d1: social, csa: ["505"]}
    themes:
      - slug: pauvrete
        libelles: {fr: "Pauvreté", en: "Poverty"}
        meta: {csa: ["505"], odd: ["1.1", "1.2"], drapeaux: [mvp]}
        sous_themes:
          - {slug: pauvrete-monetaire, fr: "Pauvreté monétaire", en: "Monetary poverty"}
          - {slug: pauvrete-multidimensionnelle, fr: "Pauvreté multidimensionnelle", en: "Multidimensional poverty"}
          - {slug: seuils-pauvrete, fr: "Seuils de pauvreté", en: "Poverty lines"}
      - slug: inegalites
        libelles: {fr: "Inégalités", en: "Inequality"}
        meta: {csa: ["505"], odd: ["10.1", "10.2"]}
        sous_themes:
          - {slug: inegalites-revenus, fr: "Inégalités de revenus et de consommation", en: "Income and consumption inequality"}
          - {slug: inegalites-territoriales, fr: "Inégalités entre provinces", en: "Inequality between provinces"}
          - {slug: indices-developpement, fr: "IDH et indices composites", en: "HDI and composite indices"}
      - slug: consommation-menages
        libelles: {fr: "Revenus et consommation des ménages", en: "Household income and consumption"}
        meta: {csa: ["106"], odd: ["1.1", "10.1"]}
        sous_themes:
          - {slug: depenses-menages, fr: "Dépenses et budget des ménages", en: "Household expenditure and budget"}
          - {slug: revenus-menages, fr: "Revenus des ménages", en: "Household income"}
          - {slug: biens-equipements, fr: "Biens durables et équipement des ménages", en: "Household durable goods"}
      - slug: protection-sociale
        libelles: {fr: "Protection sociale", en: "Social protection"}
        meta: {csa: ["107"], odd: ["1.3"]}
        sous_themes:
          - {slug: securite-sociale, fr: "Sécurité sociale et retraites", en: "Social security and pensions"}
          - {slug: transferts-sociaux, fr: "Transferts sociaux et filets de sécurité", en: "Social transfers and safety nets"}
          - {slug: action-sociale, fr: "Action sociale", en: "Social assistance services"}
      - slug: emploi-du-temps
        libelles: {fr: "Emploi du temps", en: "Time use"}
        meta: {csa: ["110"], odd: ["5.4"]}
        sous_themes:
          - {slug: travail-non-remunere, fr: "Travail domestique et de soins non rémunéré", en: "Unpaid domestic and care work"}
          - {slug: corvees-eau-bois, fr: "Temps de collecte d'eau et de bois", en: "Time spent collecting water and fuelwood"}
      - slug: bien-etre
        libelles: {fr: "Bien-être et perceptions", en: "Well-being and perceptions"}
        meta: {csa: ["505"], odd: ["16.6", "16.7"]}
        sous_themes:
          - {slug: satisfaction-vie, fr: "Satisfaction de vie", en: "Life satisfaction"}
          - {slug: perceptions-menages, fr: "Perceptions des ménages", en: "Household perceptions"}
  - slug: habitat
    libelles: {fr: "Logement, urbanisme et services de base", en: "Housing, urban development and basic services"}
    meta: {nature: [statistique], base_d1: social, csa: ["108"]}
    themes:
      - slug: logement
        libelles: {fr: "Logement", en: "Housing"}
        meta: {csa: ["108"], odd: ["11.1", "1.4"]}
        sous_themes:
          - {slug: parc-logements, fr: "Parc et caractéristiques des logements", en: "Housing stock and characteristics"}
          - {slug: statut-occupation, fr: "Statut d'occupation", en: "Tenure status"}
          - {slug: surpeuplement, fr: "Surpeuplement", en: "Overcrowding"}
          - {slug: materiaux-construction, fr: "Matériaux de construction", en: "Building materials"}
      - slug: urbanisation
        libelles: {fr: "Urbanisation et villes", en: "Urbanisation and cities"}
        meta: {csa: ["108", "507"], odd: ["11.1", "11.3", "11.7"]}
        sous_themes:
          - {slug: croissance-urbaine, fr: "Croissance urbaine", en: "Urban growth"}
          - {slug: grandes-villes, fr: "Grandes villes (Lubumbashi, Mbuji-Mayi, Kisangani, Goma…)", en: "Major cities (Lubumbashi, Mbuji-Mayi, Kisangani, Goma…)"}
          - {slug: quartiers-precaires, fr: "Quartiers précaires", en: "Informal settlements"}
          - {slug: planification-urbaine, fr: "Planification et espaces publics", en: "Urban planning and public space"}
      - slug: kinshasa
        libelles: {fr: "Kinshasa mégapole", en: "Kinshasa megacity"}
        meta: {csa: ["108", "507"], odd: ["11.1", "11.2", "11.5", "11.6"]}
        sous_themes:
          - {slug: kinshasa-population, fr: "Population et extension urbaine", en: "Population and urban expansion"}
          - {slug: kinshasa-communes, fr: "Communes de Kinshasa", en: "Kinshasa communes"}
          - {slug: kinshasa-mobilite, fr: "Mobilité urbaine", en: "Urban mobility"}
          - {slug: kinshasa-erosions-inondations, fr: "Érosions et inondations urbaines", en: "Urban erosion and flooding"}
      - slug: eau-potable
        libelles: {fr: "Eau potable", en: "Drinking water"}
        meta: {csa: ["305"], odd: ["6.1", "1.4"]}
        sous_themes:
          - {slug: acces-eau, fr: "Accès à l'eau potable", en: "Access to drinking water"}
          - {slug: qualite-eau, fr: "Qualité de l'eau de boisson", en: "Drinking water quality"}
          - {slug: reseau-distribution, fr: "Réseau public de distribution", en: "Public water supply network"}
      - slug: assainissement-hygiene
        libelles: {fr: "Assainissement et hygiène", en: "Sanitation and hygiene"}
        meta: {csa: ["305"], odd: ["6.2", "6.3"]}
        sous_themes:
          - {slug: assainissement, fr: "Accès à l'assainissement", en: "Access to sanitation"}
          - {slug: defecation-air-libre, fr: "Défécation à l'air libre", en: "Open defecation"}
          - {slug: hygiene-mains, fr: "Lavage des mains", en: "Handwashing"}
          - {slug: wash-etablissements, fr: "Eau et assainissement dans les écoles et centres de santé", en: "WASH in schools and health facilities"}
      - slug: dechets
        libelles: {fr: "Déchets et salubrité", en: "Waste and sanitation services"}
        meta: {csa: ["303", "305"], odd: ["11.6", "12.4", "12.5"]}
        sous_themes:
          - {slug: dechets-menagers, fr: "Collecte des déchets ménagers", en: "Municipal waste collection"}
          - {slug: dechets-dangereux, fr: "Déchets dangereux et électroniques", en: "Hazardous and electronic waste"}
      - slug: acces-services
        libelles: {fr: "Accès aux services de base", en: "Access to basic services"}
        meta: {csa: ["108", "505"], odd: ["1.4", "9.1"]}
        sous_themes:
          - {slug: distance-services, fr: "Distance aux services essentiels", en: "Distance to essential services"}
          - {slug: equipements-collectifs, fr: "Équipements collectifs", en: "Community facilities"}
  - slug: groupes
    libelles: {fr: "Genre et groupes de population", en: "Gender and population groups"}
    meta: {nature: [statistique], base_d1: population, csa: ["503", "504"]}
    themes:
      - slug: genre
        libelles: {fr: "Égalité femmes-hommes", en: "Gender equality"}
        meta: {csa: ["503"], odd: ["5.1", "5.2", "5.5", "5.a", "5.c"], drapeaux: [sensible]}
        sous_themes:
          - {slug: autonomisation-economique, fr: "Autonomisation économique des femmes", en: "Women's economic empowerment"}
          - {slug: participation-decision, fr: "Femmes dans la prise de décision", en: "Women in decision-making"}
          - {slug: violences-basees-genre, fr: "Violences basées sur le genre", en: "Gender-based violence"}
          - {slug: mariage-enfants, fr: "Mariage d'enfants et précoce", en: "Child and early marriage"}
      - slug: enfance
        libelles: {fr: "Enfance", en: "Children"}
        meta: {csa: ["504"], odd: ["16.2", "4.2", "8.7"], drapeaux: [sensible]}
        sous_themes:
          - {slug: protection-enfance, fr: "Protection de l'enfance", en: "Child protection"}
          - {slug: enfants-situation-rue, fr: "Enfants en situation de rue", en: "Children living and working on the streets"}
          - {slug: enfants-groupes-armes, fr: "Enfants associés aux forces et groupes armés", en: "Children associated with armed forces and groups"}
          - {slug: petite-enfance, fr: "Développement de la petite enfance", en: "Early childhood development"}
      - slug: jeunesse
        libelles: {fr: "Jeunesse", en: "Youth"}
        meta: {csa: ["504"], odd: ["8.6", "4.4"]}
        sous_themes:
          - {slug: jeunes-profil, fr: "Profil démographique des jeunes", en: "Youth demographic profile"}
          - {slug: jeunes-insertion, fr: "Insertion des jeunes", en: "Youth transition to work"}
          - {slug: jeunes-participation, fr: "Participation civique des jeunes", en: "Youth civic participation"}
      - slug: handicap
        libelles: {fr: "Handicap", en: "Disability"}
        meta: {csa: ["504"], odd: ["4.5", "8.5", "11.2", "16.7"]}
        sous_themes:
          - {slug: prevalence-handicap, fr: "Prévalence du handicap", en: "Disability prevalence"}
          - {slug: handicap-acces, fr: "Accès des personnes handicapées aux services", en: "Access of persons with disabilities to services"}
      - slug: personnes-agees
        libelles: {fr: "Personnes âgées", en: "Older persons"}
        meta: {csa: ["504"], odd: ["1.3"]}
        sous_themes:
          - {slug: vieillissement, fr: "Vieillissement", en: "Ageing"}
          - {slug: aines-protection, fr: "Revenus et protection des aînés", en: "Income and protection of older persons"}
      - slug: peuples-autochtones
        libelles: {fr: "Peuples autochtones", en: "Indigenous peoples"}
        meta: {csa: ["504", "502"], odd: ["1.4", "2.3", "4.5"], drapeaux: [sensible]}
        sous_themes:
          - {slug: autochtones-conditions-vie, fr: "Conditions de vie des peuples autochtones pygmées", en: "Living conditions of indigenous Pygmy peoples"}
          - {slug: autochtones-droits-fonciers, fr: "Droits fonciers et accès aux services", en: "Land rights and access to services"}
  - slug: culture
    libelles: {fr: "Culture, patrimoine, langues, religion et sport", en: "Culture, heritage, languages, religion and sport"}
    meta: {nature: [statistique], base_d1: culture, csa: ["109"]}
    themes:
      - slug: patrimoine
        libelles: {fr: "Patrimoine culturel et naturel", en: "Cultural and natural heritage"}
        meta: {nature: [statistique, connaissance], csa: ["109"], odd: ["11.4"]}
        sous_themes:
          - {slug: patrimoine-immateriel, fr: "Patrimoine culturel immatériel (rumba congolaise…)", en: "Intangible cultural heritage (Congolese rumba…)"}
          - {slug: patrimoine-mondial, fr: "Sites du patrimoine mondial", en: "World Heritage sites"}
          - {slug: monuments-sites, fr: "Monuments et sites classés", en: "Listed monuments and sites"}
          - {slug: architecture-patrimoine-bati, fr: "Architecture et patrimoine bâti", en: "Architecture and built heritage"}
          - {slug: archives-bibliotheques, fr: "Archives et bibliothèques", en: "Archives and libraries"}
      - slug: musees-collections
        libelles: {fr: "Musées et collections", en: "Museums and collections"}
        meta: {nature: [statistique, connaissance], csa: ["109"], odd: ["11.4"]}
        sous_themes:
          - {slug: musees, fr: "Musées et fréquentation", en: "Museums and attendance"}
          - {slug: restitution-biens-culturels, fr: "Restitution et circulation des biens culturels", en: "Restitution and circulation of cultural property"}
      - slug: langues
        libelles: {fr: "Langues", en: "Languages"}
        meta: {nature: [statistique, connaissance], csa: ["109"], odd: ["4.5"]}
        sous_themes:
          - {slug: langues-officielle-nationales, fr: "Langue officielle et langues nationales", en: "Official and national languages"}
          - {slug: diversite-linguistique, fr: "Diversité linguistique", en: "Linguistic diversity"}
          - {slug: usages-linguistiques, fr: "Langues parlées et usages", en: "Languages spoken and usage"}
      - slug: arts-industries-culturelles
        libelles: {fr: "Arts et industries culturelles", en: "Arts and cultural industries"}
        meta: {nature: [statistique, connaissance], csa: ["109"], odd: ["8.3", "8.9"]}
        sous_themes:
          - {slug: theatre-danse, fr: "Théâtre et danse", en: "Theatre and dance"}
          - {slug: cinema-audiovisuel, fr: "Cinéma et audiovisuel", en: "Film and audiovisual"}
          - {slug: arts-visuels-artisanat, fr: "Arts visuels et artisanat", en: "Visual arts and crafts"}
          - {slug: livre-edition, fr: "Livre et édition", en: "Books and publishing"}
          - {slug: mode-design, fr: "Mode et design", en: "Fashion and design"}
          - {slug: emploi-culturel, fr: "Emploi et économie de la culture", en: "Cultural employment and economy"}
      - slug: musique
        libelles: {fr: "Musique", en: "Music"}
        meta: {nature: [statistique, connaissance], csa: ["109"], odd: ["11.4", "8.3"]}
        sous_themes:
          - {slug: rumba-genres, fr: "Rumba et genres musicaux", en: "Rumba and music genres"}
          - {slug: artistes-orchestres, fr: "Artistes et orchestres", en: "Artists and bands"}
          - {slug: industrie-musicale, fr: "Industrie musicale", en: "Music industry"}
          - {slug: instruments-traditionnels, fr: "Instruments et musiques traditionnels", en: "Traditional instruments and music"}
      - slug: cuisine-alimentation
        libelles: {fr: "Cuisine et traditions alimentaires", en: "Cuisine and food traditions"}
        meta: {nature: [statistique, connaissance], csa: ["109", "106"], odd: ["11.4", "2.1"]}
        sous_themes:
          - {slug: plats-traditions-culinaires, fr: "Plats et traditions culinaires", en: "Dishes and culinary traditions"}
          - {slug: produits-locaux, fr: "Produits alimentaires locaux", en: "Local food products"}
          - {slug: habitudes-alimentaires, fr: "Habitudes alimentaires", en: "Dietary habits"}
      - slug: traditions
        libelles: {fr: "Cultures et traditions", en: "Cultures and traditions"}
        meta: {nature: [connaissance], base_d1: null, csa: ["109"], odd: ["11.4"]}
        sous_themes:
          - {slug: rites-ceremonies, fr: "Rites et cérémonies", en: "Rites and ceremonies"}
          - {slug: fetes-calendrier, fr: "Fêtes et calendrier", en: "Festivities and calendar"}
          - {slug: jeux-traditionnels, fr: "Jeux traditionnels", en: "Traditional games"}
          - {slug: habillement-parure, fr: "Habillement, coiffure et parure", en: "Dress, hairstyle and adornment"}
      - slug: pratiques-culturelles
        libelles: {fr: "Pratiques culturelles et loisirs", en: "Cultural participation and leisure"}
        meta: {csa: ["109", "110"], odd: ["11.7"]}
        sous_themes:
          - {slug: participation-culturelle, fr: "Participation culturelle", en: "Cultural participation"}
          - {slug: festivals-evenements, fr: "Festivals et événements", en: "Festivals and events"}
      - slug: religion
        libelles: {fr: "Religion et convictions", en: "Religion and beliefs"}
        meta: {nature: [statistique, connaissance], csa: ["109", "401"], odd: ["16.b"], drapeaux: [sensible]}
        sous_themes:
          - {slug: appartenance-religieuse, fr: "Appartenance religieuse déclarée", en: "Self-reported religious affiliation"}
          - {slug: confessions-organisations, fr: "Confessions et organisations reconnues", en: "Recognised denominations and organisations"}
          - {slug: confessions-services-sociaux, fr: "Confessions et services sociaux (écoles, santé)", en: "Faith-based social services (schools, health)"}
          - {slug: spiritualites-traditionnelles, fr: "Religions et spiritualités traditionnelles", en: "Traditional religions and spiritualities"}
          - {slug: histoire-religieuse, fr: "Histoire religieuse", en: "Religious history"}
      - slug: sport
        libelles: {fr: "Sport", en: "Sport"}
        meta: {nature: [statistique, connaissance], csa: ["109"], odd: ["3.4", "11.7"]}
        sous_themes:
          - {slug: pratique-sportive, fr: "Pratique sportive", en: "Sports participation"}
          - {slug: competitions-resultats, fr: "Compétitions et résultats", en: "Competitions and results"}
          - {slug: infrastructures-sportives, fr: "Infrastructures sportives", en: "Sports facilities"}
          - {slug: federations-athletes, fr: "Fédérations et athlètes", en: "Federations and athletes"}
  - slug: gouvernance
    libelles: {fr: "Gouvernance, justice, sécurité et droits humains", en: "Governance, justice, security and human rights"}
    meta: {nature: [statistique], base_d1: gouvernance, csa: ["4", "502"]}
    themes:
      - slug: gouvernements-dirigeants
        libelles: {fr: "Gouvernements et dirigeants", en: "Governments and leaders"}
        meta: {nature: [connaissance], base_d1: null, csa: ["402", "405"], odd: ["16.6", "16.7"]}
        sous_themes:
          - {slug: chefs-etat, fr: "Chefs d'État", en: "Heads of State"}
          - {slug: gouvernements-ministres, fr: "Gouvernements et ministres", en: "Governments and ministers"}
          - {slug: gouverneurs-provinces, fr: "Gouverneurs de province", en: "Provincial governors"}
          - {slug: autorites-coutumieres, fr: "Autorités coutumières", en: "Customary authorities"}
          - {slug: constitutions-textes, fr: "Constitutions et textes fondamentaux", en: "Constitutions and founding texts"}
          - {slug: symboles-nationaux, fr: "Symboles nationaux", en: "National symbols"}
      - slug: institutions-elections
        libelles: {fr: "Institutions et participation politique", en: "Institutions and political participation"}
        meta: {nature: [statistique, connaissance], csa: ["402"], odd: ["16.7", "5.5"]}
        sous_themes:
          - {slug: elections, fr: "Élections et participation électorale", en: "Elections and turnout"}
          - {slug: representation, fr: "Composition des institutions", en: "Composition of institutions"}
          - {slug: societe-civile, fr: "Société civile et associations", en: "Civil society and associations"}
      - slug: administration-decentralisation
        libelles: {fr: "Administration publique et décentralisation", en: "Public administration and decentralisation"}
        meta: {csa: ["405"], odd: ["16.6", "16.7"]}
        sous_themes:
          - {slug: decentralisation, fr: "Provinces et entités territoriales décentralisées", en: "Provinces and decentralised entities"}
          - {slug: services-publics, fr: "Accès et satisfaction envers les services publics", en: "Access to and satisfaction with public services"}
      - slug: justice
        libelles: {fr: "Justice", en: "Justice"}
        meta: {csa: ["404", "40801"], odd: ["16.3"]}
        sous_themes:
          - {slug: juridictions, fr: "Juridictions et activité judiciaire", en: "Courts and judicial activity"}
          - {slug: detention, fr: "Détention et population carcérale", en: "Detention and prison population"}
          - {slug: acces-justice, fr: "Accès à la justice et aide juridique", en: "Access to justice and legal aid"}
          - {slug: justice-coutumiere, fr: "Justice coutumière", en: "Customary justice"}
      - slug: securite-criminalite
        libelles: {fr: "Sécurité et criminalité", en: "Safety and crime"}
        meta: {csa: ["408", "40801"], odd: ["16.1", "16.3", "16.4"]}
        sous_themes:
          - {slug: infractions, fr: "Infractions enregistrées", en: "Recorded offences"}
          - {slug: victimation, fr: "Victimation et sentiment de sécurité", en: "Victimisation and perceived safety"}
          - {slug: homicides, fr: "Homicides", en: "Homicides"}
      - slug: conflits-violences
        libelles: {fr: "Conflits armés et violences", en: "Armed conflict and violence"}
        meta: {nature: [statistique, connaissance], csa: ["408"], odd: ["16.1"], drapeaux: [sensible]}
        sous_themes:
          - {slug: evenements-conflits, fr: "Événements de conflit et victimes", en: "Conflict events and casualties"}
          - {slug: zones-affectees, fr: "Zones affectées par les conflits", en: "Conflict-affected areas"}
          - {slug: ddr, fr: "Désarmement, démobilisation et réinsertion", en: "Disarmament, demobilisation and reintegration"}
          - {slug: restes-explosifs, fr: "Mines et restes explosifs de guerre", en: "Landmines and explosive remnants of war"}
      - slug: droits-humains
        libelles: {fr: "Droits humains", en: "Human rights"}
        meta: {csa: ["502", "401"], odd: ["16.10", "16.a", "16.b"], drapeaux: [sensible]}
        sous_themes:
          - {slug: violations-documentees, fr: "Violations documentées des droits humains", en: "Documented human rights violations"}
          - {slug: libertes-fondamentales, fr: "Libertés d'expression, de presse et d'association", en: "Freedom of expression, press and association"}
          - {slug: institutions-droits-humains, fr: "Institution nationale des droits humains", en: "National human rights institution"}
          - {slug: memoire-justice-transitionnelle, fr: "Mémoire et justice transitionnelle", en: "Memory and transitional justice"}
      - slug: defense-securite
        libelles: {fr: "Défense et forces de sécurité", en: "Defence and security forces"}
        meta: {nature: [statistique, connaissance], csa: ["408", "20103"], odd: ["16.1", "16.4", "16.a"], drapeaux: [sensible]}
        sous_themes:
          - {slug: forces-armees, fr: "Forces armées", en: "Armed forces"}
          - {slug: police-nationale, fr: "Police nationale", en: "National police"}
          - {slug: depenses-defense, fr: "Dépenses de défense et de sécurité", en: "Defence and security expenditure"}
          - {slug: armes-legeres, fr: "Armes légères et contrôle des armements", en: "Small arms and arms control"}
      - slug: relations-internationales
        libelles: {fr: "Relations internationales", en: "International relations"}
        meta: {nature: [statistique, connaissance], csa: ["599"], odd: ["16.8", "17.16"]}
        sous_themes:
          - {slug: diplomatie, fr: "Représentations diplomatiques", en: "Diplomatic representation"}
          - {slug: traites-accords, fr: "Traités et accords internationaux", en: "International treaties and agreements"}
          - {slug: organisations-internationales, fr: "Organisations internationales et régionales", en: "International and regional organisations"}
          - {slug: operations-paix, fr: "Opérations de paix", en: "Peace operations"}
      - slug: corruption-transparence
        libelles: {fr: "Corruption et transparence", en: "Corruption and transparency"}
        meta: {csa: ["406", "403"], odd: ["16.5", "16.10"]}
        sous_themes:
          - {slug: corruption-experience, fr: "Perception et expérience de la corruption", en: "Perception and experience of corruption"}
          - {slug: acces-information, fr: "Accès à l'information publique", en: "Public access to information"}
  - slug: crises
    libelles: {fr: "Crises, risques et action humanitaire", en: "Crises, risks and humanitarian action"}
    meta: {nature: [statistique], base_d1: gouvernance, csa: ["304"]}
    themes:
      - slug: besoins-humanitaires
        libelles: {fr: "Besoins humanitaires", en: "Humanitarian needs"}
        meta: {csa: ["304", "505"], odd: ["1.5"], drapeaux: [sensible]}
        sous_themes:
          - {slug: personnes-dans-besoin, fr: "Personnes dans le besoin", en: "People in need"}
          - {slug: acces-humanitaire, fr: "Accès et contraintes humanitaires", en: "Humanitarian access and constraints"}
      - slug: reponse-humanitaire
        libelles: {fr: "Réponse humanitaire", en: "Humanitarian response"}
        meta: {csa: ["304"], odd: ["1.5", "17.2"]}
        sous_themes:
          - {slug: financements-humanitaires, fr: "Financements humanitaires", en: "Humanitarian funding"}
          - {slug: presence-operationnelle, fr: "Présence opérationnelle", en: "Operational presence"}
          - {slug: personnes-assistees, fr: "Personnes assistées", en: "People reached"}
      - slug: catastrophes
        libelles: {fr: "Catastrophes et aléas", en: "Disasters and hazards"}
        meta: {nature: [statistique, connaissance], csa: ["304"], odd: ["1.5", "11.5", "13.1"]}
        sous_themes:
          - {slug: inondations-glissements, fr: "Inondations, glissements de terrain et érosions", en: "Floods, landslides and erosion"}
          - {slug: volcans-seismes, fr: "Volcans et séismes", en: "Volcanoes and earthquakes"}
          - {slug: aleas-climatiques, fr: "Sécheresses et aléas climatiques", en: "Droughts and climate hazards"}
          - {slug: pertes-dommages, fr: "Pertes humaines et économiques", en: "Human and economic losses"}
      - slug: urgences-sanitaires
        libelles: {fr: "Urgences sanitaires", en: "Health emergencies"}
        meta: {csa: ["304", "105"], odd: ["3.d"]}
        sous_themes:
          - {slug: riposte-epidemies, fr: "Riposte aux épidémies", en: "Epidemic response"}
          - {slug: preparation-urgences, fr: "Préparation aux urgences", en: "Emergency preparedness"}
      - slug: reduction-risques
        libelles: {fr: "Réduction des risques de catastrophe", en: "Disaster risk reduction"}
        meta: {csa: ["304", "306"], odd: ["1.5", "11.b", "13.1"]}
        sous_themes:
          - {slug: alerte-precoce, fr: "Systèmes d'alerte précoce", en: "Early warning systems"}
          - {slug: strategies-rrc, fr: "Stratégies nationales et locales de réduction des risques", en: "National and local DRR strategies"}
  - slug: economie
    libelles: {fr: "Économie, prix et entreprises", en: "Economy, prices and business"}
    meta: {nature: [statistique], base_d1: economie, csa: ["2"]}
    themes:
      - slug: comptes-nationaux
        libelles: {fr: "Comptes nationaux", en: "National accounts"}
        meta: {csa: ["20101"], odd: ["8.1", "8.2", "9.2"], drapeaux: [mvp]}
        sous_themes:
          - {slug: pib-croissance, fr: "PIB et croissance", en: "GDP and growth"}
          - {slug: valeur-ajoutee-branches, fr: "Valeur ajoutée par branche", en: "Value added by industry"}
          - {slug: comptes-provinciaux, fr: "Comptes et PIB provinciaux", en: "Provincial accounts and GDP"}
          - {slug: demande-finale, fr: "Consommation et investissement", en: "Consumption and investment"}
      - slug: prix
        libelles: {fr: "Prix", en: "Prices"}
        meta: {csa: ["205"], odd: ["2.c"], drapeaux: [mvp]}
        sous_themes:
          - {slug: ipc, fr: "Indice des prix à la consommation", en: "Consumer price index"}
          - {slug: prix-marches, fr: "Prix sur les marchés", en: "Market prices"}
          - {slug: prix-carburants, fr: "Prix des carburants", en: "Fuel prices"}
          - {slug: prix-production, fr: "Prix à la production et à l'importation", en: "Producer and import prices"}
      - slug: entreprises
        libelles: {fr: "Entreprises", en: "Businesses"}
        meta: {csa: ["202"], odd: ["8.3", "9.3"]}
        sous_themes:
          - {slug: demographie-entreprises, fr: "Création et démographie des entreprises", en: "Business registrations and demography"}
          - {slug: structure-entreprises, fr: "Structure des entreprises", en: "Business structure"}
          - {slug: climat-affaires, fr: "Climat des affaires", en: "Business climate"}
          - {slug: pme-entrepreneuriat, fr: "PME et entrepreneuriat", en: "SMEs and entrepreneurship"}
      - slug: industrie-construction
        libelles: {fr: "Industrie et construction", en: "Industry and construction"}
        meta: {csa: ["20303"], odd: ["9.2", "9.4"]}
        sous_themes:
          - {slug: production-manufacturiere, fr: "Production manufacturière", en: "Manufacturing output"}
          - {slug: agro-industrie, fr: "Agro-industrie", en: "Agro-industry"}
          - {slug: ciment-materiaux, fr: "Ciment et matériaux de construction", en: "Cement and building materials"}
          - {slug: construction-btp, fr: "Bâtiment et travaux publics", en: "Construction"}
      - slug: commerce-interieur
        libelles: {fr: "Commerce intérieur et services", en: "Domestic trade and services"}
        meta: {csa: ["20307"], odd: ["8.3"]}
        sous_themes:
          - {slug: commerce-gros-detail, fr: "Commerce de gros et de détail", en: "Wholesale and retail trade"}
          - {slug: commerce-informel, fr: "Commerce informel et petits métiers", en: "Informal trade and small trades"}
          - {slug: marches-urbains-ruraux, fr: "Marchés urbains et ruraux", en: "Urban and rural marketplaces"}
          - {slug: services-marchands, fr: "Services marchands", en: "Market services"}
      - slug: tourisme
        libelles: {fr: "Tourisme", en: "Tourism"}
        meta: {csa: ["20305"], odd: ["8.9"]}
        sous_themes:
          - {slug: arrivees-touristes, fr: "Arrivées de visiteurs", en: "Visitor arrivals"}
          - {slug: hebergement-touristique, fr: "Hébergement touristique", en: "Tourist accommodation"}
          - {slug: ecotourisme, fr: "Écotourisme et visites des parcs", en: "Ecotourism and park visits"}
      - slug: economie-sociale
        libelles: {fr: "Économie sociale et solidaire", en: "Social and solidarity economy"}
        meta: {csa: ["510"], odd: ["8.3"]}
        sous_themes:
          - {slug: cooperatives, fr: "Coopératives", en: "Cooperatives"}
          - {slug: mutuelles-associations, fr: "Mutuelles et associations économiques", en: "Mutuals and economic associations"}
  - slug: finances
    libelles: {fr: "Finances publiques, monnaie et aide extérieure", en: "Public finance, money and external assistance"}
    meta: {nature: [statistique], base_d1: economie, csa: ["201"]}
    themes:
      - slug: budget-etat
        libelles: {fr: "Budget de l'État", en: "Government budget"}
        meta: {csa: ["20103"], odd: ["16.6", "17.1"]}
        sous_themes:
          - {slug: recettes-publiques, fr: "Recettes publiques", en: "Government revenue"}
          - {slug: depenses-publiques, fr: "Dépenses publiques par nature et par fonction", en: "Government expenditure by type and function"}
          - {slug: execution-budgetaire, fr: "Exécution du budget", en: "Budget execution"}
          - {slug: finances-provinciales, fr: "Finances des provinces et des ETD", en: "Provincial and local government finance"}
      - slug: fiscalite
        libelles: {fr: "Fiscalité", en: "Taxation"}
        meta: {csa: ["20103"], odd: ["17.1"]}
        sous_themes:
          - {slug: impots-taxes, fr: "Impôts, droits et taxes", en: "Taxes and duties"}
          - {slug: pression-fiscale, fr: "Pression fiscale", en: "Tax-to-GDP ratio"}
          - {slug: fiscalite-locale, fr: "Fiscalité locale", en: "Local taxation"}
      - slug: dette-publique
        libelles: {fr: "Dette publique", en: "Public debt"}
        meta: {csa: ["20103"], odd: ["17.4"]}
        sous_themes:
          - {slug: dette-exterieure, fr: "Dette extérieure", en: "External debt"}
          - {slug: dette-interieure, fr: "Dette intérieure et arriérés", en: "Domestic debt and arrears"}
          - {slug: service-dette, fr: "Service de la dette", en: "Debt service"}
      - slug: monnaie-change
        libelles: {fr: "Monnaie, crédit et change", en: "Money, credit and exchange rates"}
        meta: {csa: ["20104"], odd: ["8.10"]}
        sous_themes:
          - {slug: taux-change, fr: "Taux de change du franc congolais", en: "Congolese franc exchange rate"}
          - {slug: agregats-monetaires, fr: "Agrégats monétaires et crédit", en: "Monetary aggregates and credit"}
          - {slug: politique-monetaire, fr: "Politique monétaire et taux directeur", en: "Monetary policy and policy rate"}
          - {slug: dollarisation, fr: "Dollarisation", en: "Dollarisation"}
      - slug: banques-inclusion
        libelles: {fr: "Banques et inclusion financière", en: "Banking and financial inclusion"}
        meta: {csa: ["20306"], odd: ["8.10", "5.a"]}
        sous_themes:
          - {slug: secteur-bancaire, fr: "Secteur bancaire", en: "Banking sector"}
          - {slug: microfinance, fr: "Microfinance", en: "Microfinance"}
          - {slug: monnaie-electronique, fr: "Monnaie électronique et mobile money", en: "E-money and mobile money"}
          - {slug: assurances, fr: "Assurances", en: "Insurance"}
      - slug: balance-paiements
        libelles: {fr: "Balance des paiements", en: "Balance of payments"}
        meta: {csa: ["20102"], odd: ["17.3", "17.4"]}
        sous_themes:
          - {slug: compte-courant, fr: "Compte courant", en: "Current account"}
          - {slug: reserves-change, fr: "Réserves de change", en: "Foreign exchange reserves"}
          - {slug: investissements-directs, fr: "Investissements directs étrangers", en: "Foreign direct investment"}
      - slug: aide-exterieure
        libelles: {fr: "Aide au développement et coopération", en: "Development assistance and cooperation"}
        meta: {csa: ["204"], odd: ["17.2", "17.3", "17.9"]}
        sous_themes:
          - {slug: apd-recue, fr: "Aide publique au développement reçue", en: "Official development assistance received"}
          - {slug: apd-secteurs, fr: "Aide par secteur et par province", en: "Aid by sector and province"}
          - {slug: projets-partenaires, fr: "Projets des partenaires", en: "Partner-funded projects"}
          - {slug: cooperation-sud-sud, fr: "Coopération Sud-Sud et triangulaire", en: "South-South and triangular cooperation"}
  - slug: echanges
    libelles: {fr: "Commerce extérieur et intégration régionale", en: "International trade and regional integration"}
    meta: {nature: [statistique], base_d1: commerce, csa: ["204"]}
    themes:
      - slug: commerce-biens
        libelles: {fr: "Commerce de marchandises", en: "Trade in goods"}
        meta: {csa: ["204"], odd: ["17.10", "17.11"]}
        sous_themes:
          - {slug: exportations, fr: "Exportations par produit", en: "Exports by product"}
          - {slug: importations, fr: "Importations par produit", en: "Imports by product"}
          - {slug: partenaires-commerciaux, fr: "Partenaires commerciaux", en: "Trading partners"}
          - {slug: termes-echange, fr: "Termes de l'échange", en: "Terms of trade"}
      - slug: commerce-services
        libelles: {fr: "Commerce de services", en: "Trade in services"}
        meta: {csa: ["204", "20102"], odd: ["17.11"]}
        sous_themes:
          - {slug: services-exportes, fr: "Exportations de services", en: "Services exports"}
          - {slug: services-importes, fr: "Importations de services", en: "Services imports"}
      - slug: commerce-transfrontalier-informel
        libelles: {fr: "Commerce transfrontalier informel", en: "Informal cross-border trade"}
        meta: {csa: ["204"], odd: ["17.11"]}
        sous_themes:
          - {slug: flux-informels, fr: "Flux aux postes frontaliers", en: "Flows at border crossings"}
          - {slug: acteurs-ctfi, fr: "Petits commerçants transfrontaliers", en: "Small-scale cross-border traders"}
      - slug: integration-regionale
        libelles: {fr: "Intégration régionale", en: "Regional integration"}
        meta: {csa: ["204"], odd: ["17.10", "17.12"]}
        sous_themes:
          - {slug: communautes-economiques, fr: "Communautés économiques régionales", en: "Regional economic communities"}
          - {slug: zlecaf, fr: "Zone de libre-échange continentale africaine", en: "African Continental Free Trade Area"}
      - slug: douanes-facilitation
        libelles: {fr: "Douanes et facilitation des échanges", en: "Customs and trade facilitation"}
        meta: {csa: ["204"], odd: ["17.10"]}
        sous_themes:
          - {slug: delais-couts-dedouanement, fr: "Délais et coûts de dédouanement", en: "Clearance time and costs"}
          - {slug: tarifs-douaniers, fr: "Tarifs douaniers", en: "Customs tariffs"}
  - slug: agriculture
    libelles: {fr: "Agriculture, élevage, pêche, forêt et alimentation", en: "Agriculture, livestock, fisheries, forestry and food"}
    meta: {nature: [statistique], base_d1: agriculture, csa: ["20301"]}
    themes:
      - slug: cultures
        libelles: {fr: "Production végétale", en: "Crop production"}
        meta: {csa: ["20301"], odd: ["2.3", "2.4"]}
        sous_themes:
          - {slug: cultures-vivrieres, fr: "Cultures vivrières", en: "Food crops"}
          - {slug: cultures-rente, fr: "Cultures de rente", en: "Cash crops"}
          - {slug: maraichage, fr: "Maraîchage et horticulture", en: "Market gardening and horticulture"}
          - {slug: superficies-rendements, fr: "Superficies et rendements", en: "Area and yields"}
          - {slug: ravageurs-maladies-cultures, fr: "Ravageurs et maladies des cultures", en: "Crop pests and diseases"}
      - slug: elevage
        libelles: {fr: "Élevage", en: "Livestock"}
        meta: {csa: ["20301"], odd: ["2.3", "2.5"]}
        sous_themes:
          - {slug: cheptel, fr: "Cheptel", en: "Livestock numbers"}
          - {slug: produits-animaux, fr: "Viande, lait et œufs", en: "Meat, milk and eggs"}
          - {slug: sante-animale, fr: "Santé animale", en: "Animal health"}
      - slug: peche-aquaculture
        libelles: {fr: "Pêche et aquaculture", en: "Fisheries and aquaculture"}
        meta: {csa: ["20301"], odd: ["14.4", "14.b", "2.3"]}
        sous_themes:
          - {slug: peche-continentale, fr: "Pêche continentale", en: "Inland fisheries"}
          - {slug: peche-maritime, fr: "Pêche maritime", en: "Marine fisheries"}
          - {slug: aquaculture, fr: "Aquaculture", en: "Aquaculture"}
      - slug: produits-forestiers
        libelles: {fr: "Forêts et produits forestiers", en: "Forestry and forest products"}
        meta: {csa: ["20301"], odd: ["15.2"]}
        sous_themes:
          - {slug: bois-oeuvre, fr: "Bois d'œuvre et concessions forestières", en: "Timber and forest concessions"}
          - {slug: bois-energie-production, fr: "Bois de chauffe et charbon de bois", en: "Fuelwood and charcoal production"}
          - {slug: pfnl, fr: "Produits forestiers non ligneux", en: "Non-timber forest products"}
      - slug: structures-agricoles
        libelles: {fr: "Structures et moyens de production", en: "Agricultural structures and inputs"}
        meta: {csa: ["20301", "60402"], odd: ["2.3", "2.a", "5.a"]}
        sous_themes:
          - {slug: exploitations-agricoles, fr: "Exploitations agricoles", en: "Agricultural holdings"}
          - {slug: foncier-agricole, fr: "Foncier agricole", en: "Agricultural land tenure"}
          - {slug: intrants-mecanisation, fr: "Intrants et mécanisation", en: "Inputs and mechanisation"}
          - {slug: encadrement-credit, fr: "Vulgarisation et crédit agricole", en: "Extension and agricultural credit"}
      - slug: securite-alimentaire
        libelles: {fr: "Sécurité alimentaire et nutrition", en: "Food security and nutrition"}
        meta: {csa: ["20301", "505"], odd: ["2.1", "2.2"]}
        sous_themes:
          - {slug: insecurite-alimentaire-aigue, fr: "Insécurité alimentaire aiguë", en: "Acute food insecurity"}
          - {slug: insecurite-alimentaire-chronique, fr: "Sous-alimentation et insécurité alimentaire chronique", en: "Undernourishment and chronic food insecurity"}
          - {slug: bilans-alimentaires, fr: "Bilans alimentaires", en: "Food balances"}
      - slug: commercialisation-agricole
        libelles: {fr: "Commercialisation agricole", en: "Agricultural marketing"}
        meta: {csa: ["20301", "205"], odd: ["2.c", "12.3"]}
        sous_themes:
          - {slug: prix-producteurs, fr: "Prix aux producteurs", en: "Producer prices"}
          - {slug: pertes-apres-recolte, fr: "Pertes après récolte", en: "Post-harvest losses"}
  - slug: mines
    libelles: {fr: "Mines et hydrocarbures", en: "Mining and hydrocarbons"}
    meta: {nature: [statistique], base_d1: ressources, csa: ["20303"]}
    themes:
      - slug: production-miniere
        libelles: {fr: "Production minière", en: "Mineral production"}
        meta: {csa: ["20303"], odd: ["8.2", "12.2"]}
        sous_themes:
          - {slug: cuivre, fr: "Cuivre", en: "Copper"}
          - {slug: cobalt, fr: "Cobalt", en: "Cobalt"}
          - {slug: or, fr: "Or", en: "Gold"}
          - {slug: diamant, fr: "Diamant", en: "Diamonds"}
          - {slug: etain-tantale-tungstene, fr: "Étain, tantale (coltan) et tungstène", en: "Tin, tantalum (coltan) and tungsten"}
          - {slug: lithium-mineraux-critiques, fr: "Lithium et autres minerais critiques", en: "Lithium and other critical minerals"}
      - slug: exportations-minieres
        libelles: {fr: "Exportations et valeur des minerais", en: "Mineral exports and value"}
        meta: {csa: ["20303", "204"], odd: ["17.11"]}
        sous_themes:
          - {slug: exportations-minerais, fr: "Exportations de minerais", en: "Mineral exports"}
          - {slug: cours-metaux, fr: "Cours internationaux des métaux", en: "International metal prices"}
      - slug: exploitation-artisanale
        libelles: {fr: "Exploitation minière artisanale", en: "Artisanal and small-scale mining"}
        meta: {csa: ["20303", "103"], odd: ["8.3", "8.7", "8.8"], drapeaux: [sensible]}
        sous_themes:
          - {slug: sites-artisanaux, fr: "Sites miniers artisanaux", en: "Artisanal mining sites"}
          - {slug: creuseurs, fr: "Creuseurs et emploi minier artisanal", en: "Artisanal miners and employment"}
          - {slug: cooperatives-minieres, fr: "Coopératives minières", en: "Mining cooperatives"}
          - {slug: zones-exploitation-artisanale, fr: "Zones d'exploitation artisanale", en: "Artisanal mining zones"}
      - slug: titres-cadastre
        libelles: {fr: "Titres et cadastre minier", en: "Mining rights and cadastre"}
        meta: {csa: ["20303"], odd: ["16.6"]}
        sous_themes:
          - {slug: titres-miniers, fr: "Titres miniers et de carrières", en: "Mining and quarry rights"}
          - {slug: entreprises-projets-miniers, fr: "Entreprises et projets miniers", en: "Mining companies and projects"}
      - slug: recettes-transparence
        libelles: {fr: "Recettes minières et transparence", en: "Mining revenue and transparency"}
        meta: {csa: ["20303", "20103", "403"], odd: ["17.1", "16.5", "16.6"]}
        sous_themes:
          - {slug: recettes-minieres, fr: "Recettes minières de l'État", en: "Government mining revenue"}
          - {slug: itie, fr: "Rapports ITIE", en: "EITI reports"}
          - {slug: beneficiaires-effectifs, fr: "Propriété effective", en: "Beneficial ownership"}
          - {slug: redevance-partage, fr: "Redevance minière et partage avec provinces et ETD", en: "Mining royalties and revenue sharing"}
      - slug: tracabilite-diligence
        libelles: {fr: "Traçabilité et devoir de diligence", en: "Traceability and due diligence"}
        meta: {csa: ["20303", "408"], odd: ["12.6", "16.4"], drapeaux: [sensible]}
        sous_themes:
          - {slug: minerais-conflits, fr: "Minerais de conflit", en: "Conflict minerals"}
          - {slug: qualification-sites, fr: "Qualification et validation des sites", en: "Site qualification and validation"}
          - {slug: travail-enfants-mines, fr: "Travail des enfants dans les mines", en: "Child labour in mining"}
      - slug: hydrocarbures
        libelles: {fr: "Hydrocarbures", en: "Hydrocarbons"}
        meta: {csa: ["20302", "20303"], odd: ["7.2", "12.c"]}
        sous_themes:
          - {slug: petrole-brut, fr: "Pétrole brut", en: "Crude oil"}
          - {slug: gaz-methane-kivu, fr: "Gaz méthane du lac Kivu", en: "Lake Kivu methane gas"}
          - {slug: blocs-petroliers, fr: "Blocs pétroliers et gaziers", en: "Oil and gas blocks"}
      - slug: impacts-miniers
        libelles: {fr: "Impacts environnementaux et sociaux des mines", en: "Environmental and social impacts of mining"}
        meta: {csa: ["20303", "302"], odd: ["12.4", "6.3", "15.1"], drapeaux: [sensible]}
        sous_themes:
          - {slug: pollution-miniere, fr: "Pollution minière", en: "Mining pollution"}
          - {slug: reinstallations, fr: "Déplacements et réinstallations", en: "Displacement and resettlement"}
  - slug: energie
    libelles: {fr: "Énergie", en: "Energy"}
    meta: {nature: [statistique], base_d1: ressources, csa: ["20302"]}
    themes:
      - slug: electricite
        libelles: {fr: "Électricité", en: "Electricity"}
        meta: {csa: ["20302"], odd: ["7.1", "7.2"]}
        sous_themes:
          - {slug: production-electrique, fr: "Production d'électricité", en: "Electricity generation"}
          - {slug: capacite-installee, fr: "Capacité installée", en: "Installed capacity"}
          - {slug: inga, fr: "Site d'Inga (Inga I, II, Grand Inga)", en: "Inga site (Inga I, II, Grand Inga)"}
          - {slug: reseau-electrique, fr: "Réseau de transport et de distribution", en: "Transmission and distribution grid"}
          - {slug: mini-reseaux, fr: "Mini-réseaux et producteurs indépendants", en: "Mini-grids and independent producers"}
      - slug: acces-energie
        libelles: {fr: "Accès à l'énergie", en: "Energy access"}
        meta: {csa: ["20302", "505"], odd: ["7.1"], drapeaux: [mvp]}
        sous_themes:
          - {slug: acces-electricite, fr: "Accès à l'électricité", en: "Access to electricity"}
          - {slug: cuisson-propre, fr: "Combustibles et technologies de cuisson propres", en: "Clean cooking fuels and technologies"}
          - {slug: solaire-hors-reseau, fr: "Solaire hors réseau", en: "Off-grid solar"}
      - slug: biomasse
        libelles: {fr: "Biomasse et bois-énergie", en: "Biomass energy"}
        meta: {csa: ["20302"], odd: ["7.1", "15.2"]}
        sous_themes:
          - {slug: consommation-bois-energie, fr: "Consommation de bois-énergie", en: "Fuelwood consumption"}
          - {slug: filieres-charbon-bois, fr: "Filières du charbon de bois", en: "Charcoal supply chains"}
      - slug: produits-petroliers
        libelles: {fr: "Produits pétroliers", en: "Petroleum products"}
        meta: {csa: ["20302"], odd: ["7.3", "12.c"]}
        sous_themes:
          - {slug: consommation-carburants, fr: "Consommation de carburants", en: "Fuel consumption"}
          - {slug: importations-produits-petroliers, fr: "Importations de produits pétroliers", en: "Petroleum product imports"}
      - slug: renouvelables-efficacite
        libelles: {fr: "Énergies renouvelables et efficacité", en: "Renewables and efficiency"}
        meta: {csa: ["20302"], odd: ["7.2", "7.3", "7.b"]}
        sous_themes:
          - {slug: part-renouvelables, fr: "Part des renouvelables", en: "Renewable share"}
          - {slug: potentiel-hydroelectrique, fr: "Potentiel hydroélectrique", en: "Hydropower potential"}
          - {slug: intensite-energetique, fr: "Intensité énergétique", en: "Energy intensity"}
      - slug: bilan-energetique
        libelles: {fr: "Bilan énergétique", en: "Energy balance"}
        meta: {csa: ["20302", "20105"], odd: ["7.2", "7.3"]}
        sous_themes:
          - {slug: bilan-national, fr: "Bilan énergétique national", en: "National energy balance"}
          - {slug: comptes-energie, fr: "Comptes physiques de l'énergie", en: "Physical energy accounts"}
  - slug: transports
    libelles: {fr: "Transports et infrastructures", en: "Transport and infrastructure"}
    meta: {nature: [statistique], base_d1: infrastructures, csa: ["20304"]}
    themes:
      - slug: fluvial-lacustre
        libelles: {fr: "Transport fluvial et lacustre", en: "Inland waterway transport"}
        meta: {csa: ["20304"], odd: ["9.1"]}
        sous_themes:
          - {slug: voies-navigables, fr: "Voies navigables", en: "Navigable waterways"}
          - {slug: ports-fluviaux, fr: "Ports et trafic fluvial", en: "River ports and traffic"}
          - {slug: flotte-fluviale, fr: "Flotte fluviale", en: "Inland fleet"}
          - {slug: securite-fluviale, fr: "Naufrages et sécurité fluviale", en: "Shipwrecks and waterway safety"}
      - slug: maritime-ports
        libelles: {fr: "Transport maritime et ports", en: "Maritime transport and seaports"}
        meta: {csa: ["20304"], odd: ["9.1"]}
        sous_themes:
          - {slug: ports-maritimes, fr: "Ports maritimes", en: "Seaports"}
          - {slug: trafic-maritime, fr: "Trafic maritime", en: "Maritime traffic"}
      - slug: routier
        libelles: {fr: "Transport routier", en: "Road transport"}
        meta: {csa: ["20304"], odd: ["9.1", "3.6", "11.2"]}
        sous_themes:
          - {slug: reseau-routier, fr: "Réseau routier et état des routes", en: "Road network and condition"}
          - {slug: parc-vehicules, fr: "Parc de véhicules", en: "Vehicle fleet"}
          - {slug: securite-routiere, fr: "Sécurité routière", en: "Road safety"}
          - {slug: accessibilite-rurale, fr: "Accessibilité rurale", en: "Rural access"}
      - slug: ferroviaire
        libelles: {fr: "Transport ferroviaire", en: "Rail transport"}
        meta: {csa: ["20304"], odd: ["9.1"]}
        sous_themes:
          - {slug: reseau-ferre, fr: "Réseau ferroviaire", en: "Rail network"}
          - {slug: trafic-ferroviaire, fr: "Trafic ferroviaire", en: "Rail traffic"}
      - slug: aerien
        libelles: {fr: "Transport aérien", en: "Air transport"}
        meta: {csa: ["20304"], odd: ["9.1"]}
        sous_themes:
          - {slug: aeroports, fr: "Aéroports et aérodromes", en: "Airports and airfields"}
          - {slug: trafic-aerien, fr: "Trafic aérien", en: "Air traffic"}
          - {slug: securite-aerienne, fr: "Sécurité aérienne", en: "Aviation safety"}
      - slug: corridors-logistique
        libelles: {fr: "Corridors et logistique", en: "Corridors and logistics"}
        meta: {csa: ["20304"], odd: ["9.1", "17.10"]}
        sous_themes:
          - {slug: corridors, fr: "Corridors de transport", en: "Transport corridors"}
          - {slug: temps-couts-transport, fr: "Temps et coûts de transport", en: "Transport time and costs"}
          - {slug: entreposage, fr: "Entreposage", en: "Warehousing"}
      - slug: transport-urbain
        libelles: {fr: "Transport urbain", en: "Urban transport"}
        meta: {csa: ["20304", "108"], odd: ["11.2"]}
        sous_themes:
          - {slug: transport-collectif, fr: "Transport collectif urbain", en: "Urban public transport"}
          - {slug: mobilite-quotidienne, fr: "Mobilité quotidienne", en: "Daily mobility"}
      - slug: grands-projets
        libelles: {fr: "Grands projets d'infrastructure", en: "Major infrastructure projects"}
        meta: {csa: ["20304", "20303"], odd: ["9.1", "9.a"]}
        sous_themes:
          - {slug: projets-infrastructures, fr: "Projets d'infrastructure", en: "Infrastructure projects"}
          - {slug: investissements-infrastructures, fr: "Investissements en infrastructures", en: "Infrastructure investment"}
  - slug: numerique
    libelles: {fr: "Numérique, télécommunications et médias", en: "Digital, telecommunications and media"}
    meta: {nature: [statistique], base_d1: infrastructures, csa: ["508"]}
    themes:
      - slug: telecommunications
        libelles: {fr: "Télécommunications", en: "Telecommunications"}
        meta: {csa: ["508"], odd: ["9.c", "17.6"]}
        sous_themes:
          - {slug: telephonie-mobile, fr: "Téléphonie mobile", en: "Mobile telephony"}
          - {slug: internet, fr: "Accès à internet", en: "Internet access"}
          - {slug: couverture-reseaux, fr: "Couverture des réseaux mobiles", en: "Mobile network coverage"}
          - {slug: infrastructures-telecom, fr: "Infrastructures (fibre, pylônes, centres de données)", en: "Infrastructure (fibre, towers, data centres)"}
          - {slug: tarifs-telecom, fr: "Prix des services de télécommunications", en: "Telecom service prices"}
          - {slug: coupures-internet, fr: "Coupures et restrictions d'Internet", en: "Internet shutdowns and restrictions"}
      - slug: usages-numeriques
        libelles: {fr: "Usages numériques", en: "Digital use"}
        meta: {csa: ["508"], odd: ["17.8", "5.b", "4.4"]}
        sous_themes:
          - {slug: tic-menages-individus, fr: "Équipement et usage TIC des ménages et individus", en: "ICT access and use by households and individuals"}
          - {slug: tic-entreprises, fr: "Usage des TIC par les entreprises", en: "ICT use by businesses"}
          - {slug: fracture-numerique, fr: "Fracture numérique", en: "Digital divide"}
      - slug: economie-numerique
        libelles: {fr: "Économie et administration numériques", en: "Digital economy and e-government"}
        meta: {csa: ["508"], odd: ["16.6", "16.9", "9.c"]}
        sous_themes:
          - {slug: e-administration, fr: "Administration électronique et identité numérique", en: "E-government and digital identity"}
          - {slug: commerce-electronique, fr: "Commerce électronique", en: "E-commerce"}
          - {slug: cybersecurite, fr: "Cybersécurité", en: "Cybersecurity"}
      - slug: medias
        libelles: {fr: "Médias", en: "Media"}
        meta: {csa: ["508", "109"], odd: ["16.10"]}
        sous_themes:
          - {slug: radio-television, fr: "Radio et télévision", en: "Radio and television"}
          - {slug: presse-ecrite, fr: "Presse écrite", en: "Print press"}
          - {slug: medias-en-ligne, fr: "Médias en ligne et réseaux sociaux", en: "Online media and social networks"}
          - {slug: securite-journalistes, fr: "Sécurité des journalistes", en: "Safety of journalists"}
      - slug: postes
        libelles: {fr: "Postes", en: "Postal services"}
        meta: {csa: ["508"], odd: ["9.1"]}
        sous_themes:
          - {slug: reseau-postal, fr: "Réseau et trafic postal", en: "Postal network and traffic"}
          - {slug: adressage, fr: "Adressage", en: "Addressing"}
  - slug: science
    libelles: {fr: "Science, technologie et innovation", en: "Science, technology and innovation"}
    meta: {nature: [statistique], base_d1: education, csa: ["206"]}
    themes:
      - slug: recherche-developpement
        libelles: {fr: "Recherche et développement", en: "Research and development"}
        meta: {csa: ["206"], odd: ["9.5"]}
        sous_themes:
          - {slug: depenses-rd, fr: "Dépenses de R&D", en: "R&D expenditure"}
          - {slug: chercheurs, fr: "Chercheurs", en: "Researchers"}
          - {slug: institutions-recherche, fr: "Institutions de recherche", en: "Research institutions"}
      - slug: production-scientifique
        libelles: {fr: "Production scientifique", en: "Scientific output"}
        meta: {csa: ["206"], odd: ["9.5", "17.6"]}
        sous_themes:
          - {slug: publications-scientifiques, fr: "Publications scientifiques", en: "Scientific publications"}
          - {slug: cooperation-scientifique, fr: "Coopération scientifique", en: "Scientific cooperation"}
      - slug: innovation-propriete
        libelles: {fr: "Innovation et propriété intellectuelle", en: "Innovation and intellectual property"}
        meta: {csa: ["206"], odd: ["9.b"]}
        sous_themes:
          - {slug: brevets-marques, fr: "Brevets, marques et propriété intellectuelle", en: "Patents, trademarks and IP"}
          - {slug: innovation-entreprises, fr: "Innovation dans les entreprises", en: "Business innovation"}
          - {slug: startups-incubateurs, fr: "Startups et incubateurs", en: "Startups and incubators"}
      - slug: savoirs-techniques
        libelles: {fr: "Savoirs et techniques traditionnels", en: "Traditional knowledge and techniques"}
        meta: {nature: [histoire, connaissance], base_d1: histoire, csa: ["206", "109"], odd: [], drapeaux: [reference_historique]}
        sous_themes:
          - {slug: metallurgie-ancienne, fr: "Métallurgie ancienne du fer et du cuivre", en: "Ancient iron and copper metallurgy"}
          - {slug: pharmacopee, fr: "Pharmacopée traditionnelle", en: "Traditional pharmacopoeia"}
          - {slug: architecture-vernaculaire, fr: "Architecture vernaculaire", en: "Vernacular architecture"}
          - {slug: techniques-fluviales, fr: "Navigation et techniques fluviales", en: "River navigation and techniques"}
          - {slug: techniques-agricoles-anciennes, fr: "Techniques agricoles anciennes", en: "Ancient farming techniques"}
      - slug: histoire-sciences
        libelles: {fr: "Histoire des sciences et des techniques", en: "History of science and technology"}
        meta: {nature: [histoire, connaissance], base_d1: histoire, csa: ["206"], odd: [], drapeaux: [reference_historique]}
        sous_themes:
          - {slug: institutions-historiques, fr: "Institutions scientifiques historiques", en: "Historical scientific institutions"}
          - {slug: jalons-scientifiques, fr: "Jalons scientifiques et techniques", en: "Scientific and technical milestones"}
      - slug: formation-scientifique
        libelles: {fr: "Formation scientifique", en: "Science education"}
        meta: {csa: ["206", "104"], odd: ["4.3", "9.5"]}
        sous_themes:
          - {slug: diplomes-stim, fr: "Diplômés en sciences et technologies", en: "STEM graduates"}
          - {slug: femmes-sciences, fr: "Femmes en sciences", en: "Women in science"}
  - slug: environnement
    libelles: {fr: "Environnement, climat et biodiversité", en: "Environment, climate and biodiversity"}
    meta: {nature: [statistique], base_d1: environnement, csa: ["3", "506"]}
    themes:
      - slug: forets
        libelles: {fr: "Forêts et couvert forestier", en: "Forests and forest cover"}
        meta: {csa: ["302"], odd: ["15.1", "15.2"]}
        sous_themes:
          - {slug: couverture-forestiere, fr: "Superficie et types de forêts", en: "Forest area and types"}
          - {slug: deforestation, fr: "Perte de couvert forestier et causes", en: "Tree cover loss and drivers"}
          - {slug: degradation-forestiere, fr: "Dégradation forestière", en: "Forest degradation"}
          - {slug: restauration, fr: "Reboisement et restauration", en: "Reforestation and restoration"}
      - slug: biodiversite
        libelles: {fr: "Biodiversité", en: "Biodiversity"}
        meta: {nature: [statistique, connaissance], csa: ["302", "306"], odd: ["15.1", "15.5", "15.7"]}
        sous_themes:
          - {slug: especes-menacees, fr: "Espèces menacées", en: "Threatened species"}
          - {slug: especes-emblematiques, fr: "Grands singes et espèces emblématiques", en: "Great apes and flagship species"}
          - {slug: aires-protegees, fr: "Aires protégées", en: "Protected areas"}
          - {slug: braconnage-commerce-faune, fr: "Braconnage et commerce illégal d'espèces", en: "Poaching and illegal wildlife trade"}
      - slug: bassin-congo
        libelles: {fr: "Bassin du Congo et tourbières", en: "Congo Basin and peatlands"}
        meta: {csa: ["302", "506"], odd: ["13.2", "15.1"]}
        sous_themes:
          - {slug: tourbieres, fr: "Tourbières de la Cuvette centrale", en: "Cuvette Centrale peatlands"}
          - {slug: carbone-forestier, fr: "Stocks de carbone", en: "Carbon stocks"}
          - {slug: services-ecosystemiques, fr: "Services écosystémiques", en: "Ecosystem services"}
      - slug: ressources-eau
        libelles: {fr: "Ressources en eau", en: "Water resources"}
        meta: {csa: ["302"], odd: ["6.4", "6.5", "6.6"]}
        sous_themes:
          - {slug: hydrologie, fr: "Débits et niveaux des cours d'eau", en: "River flows and levels"}
          - {slug: grands-lacs, fr: "Grands lacs", en: "Great Lakes"}
          - {slug: qualite-eaux-surface, fr: "Qualité des eaux de surface", en: "Surface water quality"}
          - {slug: prelevements-eau, fr: "Prélèvements et stress hydrique", en: "Water withdrawals and stress"}
      - slug: climat
        libelles: {fr: "Climat et changement climatique", en: "Climate and climate change"}
        meta: {csa: ["301", "506"], odd: ["13.1", "13.2", "13.a"]}
        sous_themes:
          - {slug: temperatures-precipitations, fr: "Températures et précipitations", en: "Temperature and precipitation"}
          - {slug: emissions-ges, fr: "Émissions de gaz à effet de serre", en: "Greenhouse gas emissions"}
          - {slug: vulnerabilite-adaptation, fr: "Vulnérabilité et adaptation", en: "Vulnerability and adaptation"}
          - {slug: finance-climat, fr: "Finance climat", en: "Climate finance"}
      - slug: pollution-qualite
        libelles: {fr: "Pollution et qualité de l'environnement", en: "Pollution and environmental quality"}
        meta: {csa: ["301", "303"], odd: ["11.6", "3.9", "12.4"]}
        sous_themes:
          - {slug: qualite-air, fr: "Qualité de l'air", en: "Air quality"}
          - {slug: pollution-eaux-sols, fr: "Pollution des eaux et des sols", en: "Water and soil pollution"}
          - {slug: produits-chimiques-mercure, fr: "Produits chimiques et mercure", en: "Chemicals and mercury"}
      - slug: gestion-environnement
        libelles: {fr: "Gestion et protection de l'environnement", en: "Environmental management and protection"}
        meta: {csa: ["306"], odd: ["15.9", "13.2"]}
        sous_themes:
          - {slug: evaluations-environnementales, fr: "Évaluations environnementales", en: "Environmental impact assessments"}
          - {slug: depenses-environnement, fr: "Dépenses de protection de l'environnement", en: "Environmental protection expenditure"}
          - {slug: engagements-internationaux, fr: "Engagements internationaux (CDN, REDD+, conventions)", en: "International commitments (NDC, REDD+, conventions)"}
      - slug: comptabilite-environnementale
        libelles: {fr: "Comptabilité environnementale", en: "Environmental-economic accounting"}
        meta: {csa: ["20105"], odd: ["15.9", "17.19"]}
        sous_themes:
          - {slug: comptes-seea, fr: "Comptes SEEA (forêts, eau, énergie)", en: "SEEA accounts (forests, water, energy)"}
          - {slug: comptes-ecosystemes, fr: "Comptes des écosystèmes", en: "Ecosystem accounts"}
  - slug: pensee
    libelles: {fr: "Pensée, lettres et savoirs", en: "Thought, letters and knowledge"}
    meta: {nature: [connaissance], base_d1: null, csa: ["109"]}
    themes:
      - slug: philosophie
        libelles: {fr: "Philosophie et pensée", en: "Philosophy and thought"}
        meta: {csa: ["109"], odd: ["4.7"]}
        sous_themes:
          - {slug: philosophie-africaine, fr: "Philosophie africaine et bantoue", en: "African and Bantu philosophy"}
          - {slug: penseurs-oeuvres, fr: "Penseurs et œuvres", en: "Thinkers and works"}
          - {slug: courants-idees, fr: "Courants d'idées", en: "Currents of thought"}
      - slug: litterature-oralite
        libelles: {fr: "Littérature et traditions orales", en: "Literature and oral traditions"}
        meta: {csa: ["109"], odd: ["4.7", "11.4"]}
        sous_themes:
          - {slug: oralite, fr: "Contes, proverbes et épopées", en: "Tales, proverbs and epics"}
          - {slug: litterature-ecrite, fr: "Littérature écrite", en: "Written literature"}
          - {slug: auteurs-oeuvres, fr: "Auteurs et œuvres", en: "Authors and works"}
      - slug: pensee-politique
        libelles: {fr: "Pensée politique et sociale", en: "Political and social thought"}
        meta: {csa: ["402"], odd: ["16.7"]}
        sous_themes:
          - {slug: mouvements-idees-politiques, fr: "Mouvements et idées politiques", en: "Political movements and ideas"}
          - {slug: discours-textes-fondateurs, fr: "Discours et textes fondateurs", en: "Speeches and founding texts"}
  - slug: histoire
    libelles: {fr: "Histoire et références historiques", en: "History and historical references"}
    meta: {nature: [histoire, connaissance], base_d1: histoire, csa: ["199", "599"]}
    themes:
      - slug: peuples-origines
        libelles: {fr: "Histoire des peuples et origines", en: "History of peoples and origins"}
        meta: {csa: ["109"], odd: [], drapeaux: [sensible, reference_historique]}
        sous_themes:
          - {slug: peuplement-ancien, fr: "Peuplement ancien et préhistoire", en: "Early settlement and prehistory"}
          - {slug: expansions-bantoues, fr: "Expansions bantoues", en: "Bantu expansions"}
          - {slug: migrations-historiques, fr: "Migrations historiques des peuples", en: "Historical migrations of peoples"}
          - {slug: aires-culturelles, fr: "Aires culturelles et linguistiques", en: "Cultural and linguistic areas"}
      - slug: royaumes-etats
        libelles: {fr: "Royaumes et États précoloniaux", en: "Precolonial kingdoms and polities"}
        meta: {csa: ["109"], odd: [], drapeaux: [reference_historique]}
        sous_themes:
          - {slug: royaume-kongo, fr: "Royaume Kongo", en: "Kingdom of Kongo"}
          - {slug: royaumes-luba-lunda, fr: "Royaumes luba et lunda", en: "Luba and Lunda kingdoms"}
          - {slug: royaume-kuba, fr: "Royaume kuba", en: "Kuba kingdom"}
          - {slug: autres-entites-precoloniales, fr: "Autres chefferies et États", en: "Other chiefdoms and polities"}
      - slug: traites
        libelles: {fr: "Esclavage et traites", en: "Slavery and slave trades"}
        meta: {csa: ["502"], odd: [], drapeaux: [sensible, reference_historique]}
        sous_themes:
          - {slug: traite-atlantique, fr: "Traite transatlantique", en: "Transatlantic slave trade"}
          - {slug: traites-orientales, fr: "Traites orientales", en: "Eastern slave trades"}
          - {slug: esclavage-afrique-centrale, fr: "Esclavage et dépendance en Afrique centrale", en: "Slavery and dependency in Central Africa"}
          - {slug: abolitions-memoire, fr: "Abolitions et mémoire", en: "Abolitions and memory"}
      - slug: conflits-guerres
        libelles: {fr: "Conflits et guerres", en: "Conflicts and wars"}
        meta: {csa: ["408"], odd: [], drapeaux: [sensible, reference_historique]}
        sous_themes:
          - {slug: guerres-precoloniales, fr: "Guerres précoloniales", en: "Precolonial wars"}
          - {slug: conquete-resistances, fr: "Conquête coloniale et résistances", en: "Colonial conquest and resistance"}
          - {slug: guerres-mondiales, fr: "Le Congo dans les guerres mondiales", en: "Congo in the World Wars"}
          - {slug: guerre-froide, fr: "Guerre froide et crise congolaise", en: "Cold War and the Congo Crisis"}
          - {slug: guerres-1996-2003, fr: "Guerres de 1996-2003", en: "Wars of 1996-2003"}
          - {slug: rebellions-secessions, fr: "Rébellions et sécessions", en: "Rebellions and secessions"}
          - {slug: conflits-depuis-2003, fr: "Conflits depuis 2003", en: "Conflicts since 2003"}
      - slug: periode-coloniale
        libelles: {fr: "Période coloniale (1885-1960)", en: "Colonial period (1885-1960)"}
        meta: {csa: ["199"], odd: [], drapeaux: [sensible, reference_historique]}
        sous_themes:
          - {slug: etat-independant-congo, fr: "État indépendant du Congo (1885-1908)", en: "Congo Free State (1885-1908)"}
          - {slug: congo-belge, fr: "Congo belge (1908-1960)", en: "Belgian Congo (1908-1960)"}
          - {slug: administration-coloniale, fr: "Administration coloniale et gouverneurs généraux", en: "Colonial administration and governors-general"}
          - {slug: statistiques-coloniales, fr: "Statistiques coloniales", en: "Colonial statistics"}
          - {slug: mouvements-anticoloniaux, fr: "Mouvements anticoloniaux et marche vers l'indépendance", en: "Anti-colonial movements and road to independence"}
      - slug: independance-apres
        libelles: {fr: "Indépendance et après (depuis 1960)", en: "Independence and after (since 1960)"}
        meta: {csa: ["199"], odd: [], drapeaux: [sensible, reference_historique]}
        sous_themes:
          - {slug: premiere-republique, fr: "Indépendance et Première République (1960-1965)", en: "Independence and First Republic (1960-1965)"}
          - {slug: zaire, fr: "Deuxième République et Zaïre (1965-1997)", en: "Second Republic and Zaire (1965-1997)"}
          - {slug: transitions-institutions, fr: "Transitions et institutions (depuis 1997)", en: "Transitions and institutions (since 1997)"}
          - {slug: changements-regime, fr: "Changements de régime et coups d'État", en: "Regime changes and coups"}
          - {slug: elections-historiques, fr: "Élections historiques", en: "Historical elections"}
      - slug: economie-historique
        libelles: {fr: "Économie et monnaies historiques", en: "Historical economy and currencies"}
        meta: {csa: ["199"], odd: [], drapeaux: [reference_historique]}
        sous_themes:
          - {slug: commerce-precolonial, fr: "Réseaux commerciaux précoloniaux", en: "Precolonial trade networks"}
          - {slug: monnaies-historiques, fr: "Monnaies historiques", en: "Historical currencies"}
          - {slug: inflation-historique, fr: "Inflation et hyperinflations historiques", en: "Historical inflation and hyperinflations"}
          - {slug: economie-coloniale, fr: "Économie coloniale et travail forcé", en: "Colonial economy and forced labour"}
          - {slug: histoire-miniere-industrielle, fr: "Histoire minière et industrielle", en: "Mining and industrial history"}
      - slug: epidemies-fleaux
        libelles: {fr: "Épidémies, famines et fléaux", en: "Epidemics, famines and scourges"}
        meta: {csa: ["199", "105"], odd: [], drapeaux: [reference_historique]}
        sous_themes:
          - {slug: epidemies-historiques, fr: "Épidémies historiques", en: "Historical epidemics"}
          - {slug: famines-crises-alimentaires, fr: "Famines et crises alimentaires historiques", en: "Historical famines and food crises"}
          - {slug: histoire-medecine, fr: "Histoire de la médecine et de la santé publique", en: "History of medicine and public health"}
      - slug: series-historiques
        libelles: {fr: "Séries statistiques historiques", en: "Historical statistical series"}
        meta: {nature: [histoire], csa: ["60401", "60405"], odd: ["17.19"], drapeaux: [reference_historique]}
        sous_themes:
          - {slug: recensements-historiques, fr: "Recensements et enquêtes historiques", en: "Historical censuses and surveys"}
          - {slug: annuaires-anciens, fr: "Annuaires statistiques anciens", en: "Historical statistical yearbooks"}
          - {slug: decoupages-historiques, fr: "Découpages administratifs historiques", en: "Historical administrative divisions"}
          - {slug: toponymie-historique, fr: "Toponymie historique", en: "Historical place names"}
  - slug: statistique
    libelles: {fr: "Système statistique et métadonnées", en: "Statistical system and metadata"}
    meta: {nature: [statistique], base_d1: catalogue, csa: ["6", "7"]}
    themes:
      - slug: operations-statistiques
        libelles: {fr: "Opérations statistiques", en: "Statistical operations"}
        meta: {csa: ["604"], odd: ["17.18", "17.19"]}
        sous_themes:
          - {slug: recensements-operations, fr: "Recensements", en: "Censuses"}
          - {slug: enquetes-menages, fr: "Enquêtes auprès des ménages", en: "Household surveys"}
          - {slug: enquetes-entreprises, fr: "Recensements et enquêtes d'entreprises", en: "Business censuses and surveys"}
          - {slug: sources-administratives, fr: "Sources administratives", en: "Administrative sources"}
      - slug: nomenclatures
        libelles: {fr: "Nomenclatures et classifications", en: "Classifications"}
        meta: {csa: ["602"], odd: ["17.18"]}
        sous_themes:
          - {slug: listes-codes, fr: "Listes de codes", en: "Code lists"}
          - {slug: correspondances, fr: "Tables de correspondance", en: "Correspondence tables"}
      - slug: capacite-statistique
        libelles: {fr: "Capacité statistique", en: "Statistical capacity"}
        meta: {csa: ["702", "708"], odd: ["17.18", "17.19"]}
        sous_themes:
          - {slug: indicateurs-capacite, fr: "Indicateurs de capacité statistique", en: "Statistical capacity indicators"}
          - {slug: strategie-statistique, fr: "Stratégie nationale de développement de la statistique", en: "National strategy for the development of statistics"}
          - {slug: financement-statistique, fr: "Financement de la statistique", en: "Statistics funding"}
      - slug: qualite-diffusion
        libelles: {fr: "Qualité et diffusion", en: "Quality and dissemination"}
        meta: {csa: ["703", "610"], odd: ["17.18"]}
        sous_themes:
          - {slug: calendrier-diffusion, fr: "Calendrier de diffusion", en: "Release calendar"}
          - {slug: qualite-metadonnees, fr: "Qualité et métadonnées", en: "Quality and metadata"}
```

### R2. Règles d'identifiants et extension de la table `theme`

1. **Grammaire des slugs** :
   - `^[a-z0-9]+(-[a-z0-9]+)*$`, 40 caractères au plus ;
   - français sans accents, comme le dépôt, qui est en français ;
   - identifiant complet = slugs joints par des points (`domaine.theme.sous-theme`), comme `population.structure` dans le rapport 01 [doc interne].
2. **Immuabilité** :
   - un slug publié ne change jamais, même si son libellé change ;
   - un nœud retiré passe à `statut = 'obsolete'` avec `remplace_par` ;
   - le fichier `themes.yml` suit un versionnement sémantique (`MAJEUR.MINEUR.CORRECTIF`) : ajout = mineur, retrait ou fusion = majeur.
   - C'est la même logique que les identifiants entiers stables de SIDRA (rapport 01 §2.1.2) [déduit].
3. **URL indépendantes de la langue** : `rdcdata.org/{langue}/themes/sante/maladies-transmissibles/paludisme`. Le slug reste en français dans les quatre langues, comme l'IBGE garde ses chemins en portugais (`/estatisticas/sociais/saude` [extrait]). Seuls les libellés sont traduits.
4. **Libellés** : `fr` et `en` sont fournis ici pour les 711 nœuds. Les libellés `ln` et `sw` **ne sont pas inventés** : ils sont à produire par des traducteurs avec un glossaire (voir Q4).
5. **DDL proposée** (extension de la table `theme` du rapport 01, compatible SQLite et D1) [déduit] :

```sql
CREATE TABLE theme (
  id           TEXT PRIMARY KEY,                 -- 'sante.maladies-transmissibles.paludisme'
  parent_id    TEXT REFERENCES theme(id),
  niveau       INTEGER NOT NULL CHECK (niveau IN (1,2,3)),
  slug         TEXT NOT NULL CHECK (slug GLOB '[a-z0-9]*'),
  ordre        INTEGER NOT NULL,
  libelle_fr   TEXT NOT NULL,
  libelle_en   TEXT NOT NULL,
  libelle_ln   TEXT,                             -- à traduire
  libelle_sw   TEXT,                             -- à traduire
  base_d1      TEXT NOT NULL,                    -- binding de la base des observations
  statut       TEXT NOT NULL DEFAULT 'prevu' CHECK (statut IN ('prevu','actif','obsolete')),
  sensible     INTEGER NOT NULL DEFAULT 0,
  reference_historique INTEGER NOT NULL DEFAULT 0,
  remplace_par TEXT REFERENCES theme(id),
  version_introduite TEXT NOT NULL               -- version de themes.yml
);
CREATE TABLE theme_csa (theme_id TEXT REFERENCES theme(id), csa_code TEXT, PRIMARY KEY (theme_id, csa_code));
CREATE TABLE theme_odd (theme_id TEXT REFERENCES theme(id), cible TEXT, PRIMARY KEY (theme_id, cible)); -- '3.3'
CREATE TABLE agregat_theme (                     -- thème principal + secondaires
  agregat_id INTEGER, theme_id TEXT REFERENCES theme(id),
  role TEXT NOT NULL CHECK (role IN ('principal','secondaire')),
  PRIMARY KEY (agregat_id, theme_id)
);
CREATE UNIQUE INDEX un_principal ON agregat_theme(agregat_id) WHERE role = 'principal';
```

### R3. Collections transversales (hors arbre)

Ces collections sont des étiquettes N:M sur les agrégats, les variables ou les séries, et non des branches de l'arbre, comme Eurostat sépare ses thèmes de ses « EU policy indicators » [doc, §2.1.4] :

| Collection (slug) | Contenu | Source de la liste |
|---|---|---|
| `odd` | Objectifs → cibles → indicateurs → séries UNSD | Liste officielle (Excel français) et paliers [doc] |
| `odd-rdc-prioritaires` | Les 38 cibles et 58 indicateurs contextualisés (2016) | Rapport national de contextualisation [extrait, à confirmer] |
| `pnsd` | Indicateurs du plan national stratégique de développement en vigueur | À identifier (autre mission) |
| `profils-provinciaux` | Les quelque 30 indicateurs du MVP par province | Cadrage du projet |
| `reference-historique` | Tout agrégat de la base `histoire` | Cadrage du projet |
| `genre` | Indicateurs ventilés par sexe, en miroir du domaine CSA 503 | CSA [doc] |
| `agenda-2063` | Indicateurs de l'Union africaine | [non vérifié] |

### R4. Classifications à charger comme codelists, par priorité (livrable b)

Règle générale : toute classification est chargée comme une **`nomenclature` versionnée** (rapport 01 : classification → nomenclature → catégorie), avec ses **tables de correspondance**. On ne remplace jamais une version par une autre : on ajoute une nouvelle version.

| Prio. | Codelist | Version à charger | Usage dans rdcdata | Chargement | Points d'attention |
|---|---|---|---|---|---|
| **P0** | P-codes COD-AB et identifiants territoriaux | COD-AB 2026 v01 et anciens `srcid` | Dimension territoire | Voir mission 04 | Plusieurs systèmes de codes concurrents (rapport 04) |
| **P0** | M49 + ISO 3166-1 alpha-2/alpha-3 | Liste M49 en ligne | Pays partenaires (commerce, diaspora, réfugiés), comparaisons | Export M49 (libellés français) [doc] | Licence ISO à vérifier ; préférer M49 comme pivot |
| **P0** | Listes transversales SDMX | CL_SEX 2.1, CL_AGE 1.0, CL_FREQ 2.1, CL_OBS_STATUS 2.3, CL_CONF_STATUS 1.4, CL_UNIT_MULT 1.1, CL_DECIMALS 1.0, CL_CIVIL_STATUS 1.0, CL_CURRENCY 1.0 | Dimensions et attributs communs | SDMX-ML du registre mondial [doc], converti en YAML | Libellés français à rédiger |
| **P0** | `milieu` national (urbain/rural) | Liste rdcdata | Désagrégation des enquêtes | YAML maison | **Ne pas confondre avec CL_DEG_URB** (§2.3) |
| **P0** | ODD : objectifs, cibles, indicateurs, paliers, codes de séries | Cadre « après raffinement 2026 » ; paliers au 30/03/2026 | Collection `odd`, table `theme_odd` | Excel français [doc] ; codes de séries par une **extraction unique et ponctuelle** de l'API (pas de boucle) | Versionner chaque année (raffinements annuels) |
| **P0** | CSA 2.0 | 2.0 (préparer la 2.1) | `theme_csa` | XLSX [doc] | Vérifier l'adoption de la 2.1 (Q5) |
| **P0** | Groupes de la Banque mondiale | FY2027 | Groupes de comparaison | XLSX [doc] | Change chaque 1er juillet ; garder l'historique |
| **P0** | Langues : ISO 639-1 pour l'interface (fr, ln, sw, en) ; ISO 639-3 pour la diversité linguistique | Tables du 15/10/2026 | `culture.langues`, i18n | TSV [doc] | **Ne pas offrir la liste ISO 639-3 complète au téléchargement** (conditions SIL [doc]) ; ne publier que les codes utilisés, avec attribution |
| **P1** | CITI rév.4 + **NAEMA rév.1 / NOPEMA rév.1** | rév.4 ; NAEMA rév.1 | Branches d'activité (RGE, comptes, emploi) | SDMX `CL_ACTIVITY` (CITI) [doc] ; NAEMA à saisir depuis le PDF AFRISTAT | **C'est la pratique de l'INS** [doc] ; correspondance NAEMA ↔ CITI 4 ↔ CITI 5 |
| **P1** | CITE 2011 + ISCED-F 2013 | 2011 / 2013 | Niveaux et domaines d'études | ISU [extrait] | Révision attendue en 2027 |
| **P1** | CITP-08 | 08 | Professions | Excel/CSV en français de l'OIT [extrait] | Révision en cours |
| **P1** | ICSE-18 (statut dans l'emploi) | 18 | `travail.emploi-informel.statut-emploi` | [non vérifié] | — |
| **P1** | COICOP 2018 (+ COICOP 1999 si l'IPC de l'INS l'utilise) | 2018 | Dépenses des ménages, IPC | SDMX `CL_COICOP_2018` [doc] ; libellés français de l'ECOICOP v2 (INSEE) [extrait] | Version utilisée par l'IPC congolais inconnue (Q7) |
| **P1** | COFOG | 1999 | Dépenses publiques par fonction | SDMX `CL_COFOG` [doc] | Révision en 2027 ou 2028 |
| **P1** | SH 2022 → SH 2028 ; CTCI rév.4 ; BEC rév.5 | SH 2022, puis 2028 au 01/01/2028 | Commerce extérieur, exportations minières | Concordances OMD [extrait] | **Droits de l'OMD à clarifier** (Q8) ; SH6 dans R2, SH2/SH4 dans D1 |
| **P1** | CPC 2.1 / 3.0 et CPC élargie à l'agriculture (FAO) ; FCL en correspondance historique | CPC 2.1 élargie (FAOSTAT) | Produits agricoles | Caliper FAO (CSV) [extrait] | FCL dépréciée [doc] |
| **P1** | CIM-11 (et CIM-10 si le système d'information sanitaire l'utilise) | Édition courante | Causes de décès, morbidité | API de l'OMS [extrait] | **CC BY-ND** : pas de traduction en lingala ou en swahili ni de correspondance sans accord de l'OMS [doc + extrait] |
| **P2** | ICCS v1.0 | 2015 | `gouvernance.securite-criminalite` | ONUDC (français) [extrait] | — |
| **P2** | FCS UNESCO 2009 (domaines culturels) | 2009 | `culture.*` | PDF français [extrait] | Liste à saisir à la main |
| **P2** | Catégories d'aires protégées et Liste rouge de l'UICN ; secteurs du GIEC 2006 ; IPC (phases de sécurité alimentaire) ; ICATUS 2016 ; questions du Groupe de Washington | — | Environnement, sécurité alimentaire, emploi du temps, handicap | [non vérifié] | À vérifier par les missions concernées |
| **P2** | CITI rév.5 / CPC 3.0 / SH 2028 en principal | — | Bascule | Correspondances | Quand l'INS et AFRISTAT migreront |

### R5. Correspondance thèmes ↔ ODD ↔ bases D1 (livrable c)

**R5.1 Bases D1** : 13 bases thématiques + `catalogue`, soit 14 bases, et 42 pour trois environnements. Cela impose l'offre Workers Paid, déjà requise d'après le rapport 02. Nommage : `database_name = rdcdata-<base>`, binding `DB_<BASE>` [déduit].

| Base D1 | Domaines (thème principal) | Thèmes | Sous-thèmes |
|---|---|---|---|
| `agriculture` | `agriculture` | 7 | 23 |
| `catalogue` | `statistique`, `territoire` | 5 | 16 |
| `commerce` | `echanges` | 5 | 12 |
| `culture` | `culture` | 9 | 34 |
| `economie` | `economie`, `finances` | 14 | 50 |
| `education` | `education`, `science` | 9 | 29 |
| `environnement` | `environnement`, `territoire` | 11 | 37 |
| `gouvernance` | `crises`, `gouvernance` | 14 | 43 |
| `histoire` | `histoire`, `science` | 11 | 48 |
| `infrastructures` | `numerique`, `transports` | 13 | 40 |
| `population` | `groupes`, `migrations`, `population` | 15 | 46 |
| `ressources` | `energie`, `mines` | 14 | 43 |
| `sante` | `sante` | 7 | 31 |
| `social` | `conditions-vie`, `habitat`, `travail` | 18 | 54 |

Raisons du regroupement [déduit] :
1. Les thèmes les plus consultés (population, santé, économie) ont chacun **leur propre base**, parce que chaque base est mono-thread : on répartit ainsi la charge.
2. On regroupe les domaines qui se consultent ensemble : mines + énergie, transports + numérique, économie + finances, travail + conditions de vie + habitat.
3. `histoire` est isolée pour **garantir la séparation** des données « référence historique ».
4. `catalogue` porte la taxonomie, les codelists et le référentiel territorial (`territoire.decoupage-administratif`). Les autres thèmes du domaine `territoire` (relief, sols, toponymie) sont des **indicateurs** et vont dans `environnement`.

**R5.2 Règles de dimensionnement** [déduit, ordre de grandeur] :
- Une observation coûte environ 100 à 150 octets, index compris, soit environ 65 à 100 millions de lignes pour 10 Go.
- **Seuil d'alerte à 5 Go par base.** Au-delà, on scinde la base (ex. `sante` → `sante` + `sante-routine`), sans toucher à la taxonomie : seul `theme.base_d1` change.
- **D1 ne stocke que les agrégats jusqu'au niveau de la zone de santé ou du territoire.** Vont dans **R2 (Parquet ou GeoParquet)** :
  - les séries DHIS2 par **aire de santé** (9 566 aires, rapport 04) ;
  - le commerce **SH6 × partenaire** (5 852 sous-positions en SH 2028 [extrait]) ;
  - les **événements** de conflit ;
  - les **rasters** (forêt, climat, population maillée).
- Exemple : 519 zones de santé × 1 000 séries × 12 mois × 10 ans ≈ 62 millions de lignes, ce qui frôle la limite. Seule une **sélection de séries mensuelles** par zone de santé va donc dans D1.

**R5.3 Matrice ODD → thèmes → bases** (générée à partir de `theme_odd` ; rattachement au niveau des **cibles**, que les révisions annuelles ne modifient pas) :

| ODD | Thèmes rattachés | Bases D1 |
|---|---|---|
| 1 | `conditions-vie.consommation-menages`, `conditions-vie.pauvrete`, `conditions-vie.protection-sociale`, `crises.besoins-humanitaires`, `crises.catastrophes`, `crises.reduction-risques`, `crises.reponse-humanitaire`, `education.ressources-education`, `groupes.personnes-agees`, `groupes.peuples-autochtones`, `habitat.acces-services`, `habitat.eau-potable`, `habitat.logement`, `sante.financement-sante`, `territoire.occupation-sols` | `education`, `environnement`, `gouvernance`, `population`, `sante`, `social` |
| 2 | `agriculture.commercialisation-agricole`, `agriculture.cultures`, `agriculture.elevage`, `agriculture.peche-aquaculture`, `agriculture.securite-alimentaire`, `agriculture.structures-agricoles`, `culture.cuisine-alimentation`, `economie.prix`, `groupes.peuples-autochtones`, `sante.sante-enfant-nutrition` | `agriculture`, `culture`, `economie`, `population`, `sante` |
| 3 | `crises.urgences-sanitaires`, `culture.sport`, `environnement.pollution-qualite`, `population.natalite-fecondite`, `sante.etat-sante`, `sante.financement-sante`, `sante.maladies-non-transmissibles`, `sante.maladies-transmissibles`, `sante.sante-enfant-nutrition`, `sante.sante-reproductive`, `sante.systeme-sante`, `transports.routier` | `culture`, `environnement`, `gouvernance`, `infrastructures`, `population`, `sante` |
| 4 | `culture.langues`, `education.acces-participation`, `education.alphabetisation-competences`, `education.formation-technique`, `education.parcours-resultats`, `education.ressources-education`, `groupes.enfance`, `groupes.handicap`, `groupes.jeunesse`, `groupes.peuples-autochtones`, `numerique.usages-numeriques`, `pensee.litterature-oralite`, `pensee.philosophie`, `science.formation-scientifique` | `culture`, `education`, `graphe`, `infrastructures`, `population` |
| 5 | `agriculture.structures-agricoles`, `conditions-vie.emploi-du-temps`, `finances.banques-inclusion`, `gouvernance.institutions-elections`, `groupes.genre`, `numerique.usages-numeriques`, `sante.sante-reproductive`, `territoire.occupation-sols` | `agriculture`, `economie`, `environnement`, `gouvernance`, `infrastructures`, `population`, `sante`, `social` |
| 6 | `environnement.ressources-eau`, `habitat.assainissement-hygiene`, `habitat.eau-potable`, `mines.impacts-miniers`, `territoire.geographie-physique` | `environnement`, `ressources`, `social` |
| 7 | `energie.acces-energie`, `energie.bilan-energetique`, `energie.biomasse`, `energie.electricite`, `energie.produits-petroliers`, `energie.renouvelables-efficacite`, `mines.hydrocarbures` | `ressources` |
| 8 | `culture.arts-industries-culturelles`, `culture.musique`, `economie.commerce-interieur`, `economie.comptes-nationaux`, `economie.economie-sociale`, `economie.entreprises`, `economie.tourisme`, `finances.banques-inclusion`, `finances.monnaie-change`, `groupes.enfance`, `groupes.handicap`, `groupes.jeunesse`, `mines.exploitation-artisanale`, `mines.production-miniere`, `travail.emploi-informel`, `travail.population-active`, `travail.remunerations-conditions`, `travail.travail-enfants-force` | `culture`, `economie`, `population`, `ressources`, `social` |
| 9 | `economie.comptes-nationaux`, `economie.entreprises`, `economie.industrie-construction`, `habitat.acces-services`, `numerique.economie-numerique`, `numerique.postes`, `numerique.telecommunications`, `science.formation-scientifique`, `science.innovation-propriete`, `science.production-scientifique`, `science.recherche-developpement`, `transports.aerien`, `transports.corridors-logistique`, `transports.ferroviaire`, `transports.fluvial-lacustre`, `transports.grands-projets`, `transports.maritime-ports`, `transports.routier` | `economie`, `education`, `infrastructures`, `social` |
| 10 | `conditions-vie.consommation-menages`, `conditions-vie.inegalites`, `migrations.deplacements-forces`, `migrations.diaspora`, `migrations.migrations-internationales`, `migrations.migrations-internes`, `travail.remunerations-conditions` | `population`, `social` |
| 11 | `crises.catastrophes`, `crises.reduction-risques`, `culture.cuisine-alimentation`, `culture.musees-collections`, `culture.musique`, `culture.patrimoine`, `culture.pratiques-culturelles`, `culture.sport`, `culture.traditions`, `environnement.pollution-qualite`, `groupes.handicap`, `habitat.dechets`, `habitat.kinshasa`, `habitat.logement`, `habitat.urbanisation`, `pensee.litterature-oralite`, `territoire.localites-toponymie`, `transports.routier`, `transports.transport-urbain` | `culture`, `environnement`, `gouvernance`, `graphe`, `infrastructures`, `population`, `social` |
| 12 | `agriculture.commercialisation-agricole`, `energie.produits-petroliers`, `environnement.pollution-qualite`, `habitat.dechets`, `mines.hydrocarbures`, `mines.impacts-miniers`, `mines.production-miniere`, `mines.tracabilite-diligence` | `agriculture`, `environnement`, `ressources`, `social` |
| 13 | `crises.catastrophes`, `crises.reduction-risques`, `environnement.bassin-congo`, `environnement.climat`, `environnement.gestion-environnement` | `environnement`, `gouvernance` |
| 14 | `agriculture.peche-aquaculture` | `agriculture` |
| 15 | `agriculture.produits-forestiers`, `energie.biomasse`, `environnement.bassin-congo`, `environnement.biodiversite`, `environnement.comptabilite-environnementale`, `environnement.forets`, `environnement.gestion-environnement`, `mines.impacts-miniers`, `territoire.geographie-physique`, `territoire.occupation-sols` | `agriculture`, `environnement`, `ressources` |
| 16 | `conditions-vie.bien-etre`, `culture.religion`, `finances.budget-etat`, `gouvernance.administration-decentralisation`, `gouvernance.conflits-violences`, `gouvernance.corruption-transparence`, `gouvernance.defense-securite`, `gouvernance.droits-humains`, `gouvernance.gouvernements-dirigeants`, `gouvernance.institutions-elections`, `gouvernance.justice`, `gouvernance.relations-internationales`, `gouvernance.securite-criminalite`, `groupes.enfance`, `groupes.handicap`, `migrations.deplacements-forces`, `mines.recettes-transparence`, `mines.titres-cadastre`, `mines.tracabilite-diligence`, `numerique.economie-numerique`, `numerique.medias`, `pensee.pensee-politique`, `population.etat-civil`, `travail.emploi-public` | `culture`, `economie`, `gouvernance`, `graphe`, `infrastructures`, `population`, `ressources`, `social` |
| 17 | `crises.reponse-humanitaire`, `echanges.commerce-biens`, `echanges.commerce-services`, `echanges.commerce-transfrontalier-informel`, `echanges.douanes-facilitation`, `echanges.integration-regionale`, `environnement.comptabilite-environnementale`, `finances.aide-exterieure`, `finances.balance-paiements`, `finances.budget-etat`, `finances.dette-publique`, `finances.fiscalite`, `gouvernance.relations-internationales`, `histoire.series-historiques`, `migrations.diaspora`, `mines.exportations-minieres`, `mines.recettes-transparence`, `numerique.telecommunications`, `numerique.usages-numeriques`, `population.effectifs`, `population.etat-civil`, `population.mortalite`, `population.structure`, `science.production-scientifique`, `statistique.capacite-statistique`, `statistique.nomenclatures`, `statistique.operations-statistiques`, `statistique.qualite-diffusion`, `territoire.decoupage-administratif`, `transports.corridors-logistique` | `catalogue`, `commerce`, `economie`, `education`, `environnement`, `gouvernance`, `histoire`, `infrastructures`, `population`, `ressources` |

Lecture :
- L'ODD 14 (vie aquatique) n'est rattaché qu'à la pêche, ce qui reflète la façade maritime très courte de la RDC [déduit].
- L'ODD 17 est très transversal (finances, commerce, statistique, numérique).
- Les thèmes de `histoire` n'ont volontairement **aucun rattachement ODD**, sauf `series-historiques` (17.19).
- « graphe » dans la colonne des bases : thème de la couche connaissance seule, rattaché à une cible pour la navigation mais sans séries D1 (ex. `gouvernance.gouvernements-dirigeants`, `pensee.*`).

### R6. Validation par le prototype : rattachement des 14 indicateurs WDI

| Code WDI (prototype) | Thème principal proposé | Base proposée | Base du prototype | Cible ODD |
|---|---|---|---|---|
| SP.POP.TOTL, SP.POP.GROW | `population.effectifs` (estimations-projections) | population | population | — |
| SP.URB.TOTL.IN.ZS | `population.structure` (milieu-residence) | population | population | (11.1, secondaire) |
| SP.DYN.TFRT.IN | `population.natalite-fecondite` (fecondite) | population | population | 3.7 |
| SP.DYN.LE00.IN | `sante.etat-sante` (esperance-vie) | sante | health | 3.x (contexte) |
| SP.DYN.IMRT.IN, SH.DYN.MORT | `sante.etat-sante` (mortalite-infanto-juvenile) | sante | health | 3.2 |
| SH.STA.MMRT | `sante.sante-reproductive` (mortalite-maternelle) | sante | health | 3.1 |
| SH.IMM.MEAS | `sante.sante-enfant-nutrition` (vaccination) | sante | health | 3.b |
| SI.POV.DDAY | `conditions-vie.pauvrete` (pauvrete-monetaire) | social | economy | 1.1 |
| NY.GDP.MKTP.CD, NY.GDP.MKTP.KD.ZG, NY.GDP.PCAP.CD | `economie.comptes-nationaux` (pib-croissance) | economie | economy | 8.1 |
| FP.CPI.TOTL.ZG | `economie.prix` (ipc) | economie | economy | — |

- Les 14 indicateurs trouvent tous leur place. L'espérance de vie et la mortalité infantile sont mises dans `sante`, comme dans la CSA (105 [doc]) et le prototype.
- **Un seul écart** : la pauvreté (`SI.POV.DDAY`) passerait de `economy` à `social`.
- **Action** : renommer les bases locales `health` → `sante` et `economy` → `economie`, et ajouter `social`, si aucune base distante n'existe encore (Q2). Cela ne demande aucune commande `--remote`.

### R7. Volet ODD : intégrer, exporter, coopérer plutôt que dupliquer

1. **Module ODD dans rdcdata**, et non un portail séparé : des pages objectif → cible → indicateur, alimentées par la collection `odd`. Chaque indicateur montre (a) les séries nationales et provinciales de rdcdata, (b) les séries de la base mondiale de l'UNSD avec leur code de série, (c) le palier et la date de version du cadre.
2. **Export compatible Open SDG** : un CSV par indicateur (`Year`, désagrégations, `GeoCode` = P-code, `Units`, `Value`, cellule vide = total [doc]). Il est ainsi possible d'**alimenter odd-dashboard.cd** (OCDD et École de santé publique, données figées depuis le 29/07/2022 [doc]).
3. **Export SDMX** suivant les guides de structure de données ODD (SDG DSD) de l'UNSD, pour la transmission aux agences responsables [extrait : https://unstats.un.org/sdgs/files/SDG-DSD-Guidelines.pdf].
4. **Proposer un partenariat à l'OCDD et à l'École de santé publique de Kinshasa** : rdcdata deviendrait l'entrepôt de données et la plateforme ODD leur vitrine. Cela éviterait deux chiffres différents pour un même indicateur [déduit].
5. **Suivre le statut de déclaration** comme la page « reporting status » d'Open SDG : pour chaque indicateur, « disponible national », « disponible provincial », « seulement mondial modélisé » ou « absent ». Cela donne une feuille de route pour les futurs agrégats [déduit].

### R8. Règles éditoriales pour les thèmes marqués `sensible`

Thèmes concernés : `groupes.genre` (violences basées sur le genre), `gouvernance.defense-securite`, `histoire.conflits-guerres`, `migrations.deplacements-forces`, `travail.travail-enfants-force`, `groupes.enfance`, `groupes.peuples-autochtones`, `culture.religion`, `gouvernance.conflits-violences`, `gouvernance.droits-humains`, `crises.besoins-humanitaires`, `mines.exploitation-artisanale`, `mines.tracabilite-diligence`, `mines.impacts-miniers`, `histoire.peuples-origines`, `histoire.traites`, `histoire.periode-coloniale`, `histoire.independance-apres`.

Règles [déduit, à valider par la mission juridique 06] :
1. Uniquement des **agrégats sourcés**, jamais de données individuelles ou nominatives.
2. **Aucun décompte ethnique** rattaché à la politique actuelle : `histoire.peuples-origines.aires-culturelles` traite des aires culturelles et linguistiques comme **patrimoine et géographie**, conformément au cadrage.
3. Religion : seulement l'**appartenance déclarée dans des enquêtes publiques**, avec la question posée citée.
4. Conflits : on cite la source et sa méthode (événements rapportés ≠ total réel). On ne **nomme pas de groupes armés** dans les libellés de l'interface sans validation éditoriale.
5. Petits effectifs : seuil de masquage défini dans la politique de diffusion (attribut `CONF_STATUS` de SDMX [doc]).
6. Avant leur ouverture publique, ces thèmes passent en revue devant un **comité éditorial** (Q10).

### R9. Gouvernance de la taxonomie

1. Le **fichier `themes.yml` fait foi** ; la base D1 `catalogue` est générée à partir de lui. Chaque modification passe par une demande de fusion (*pull request*) en français, contrôlée par un script de validation (le script qui a produit ce rapport fait déjà ces contrôles).
2. **Revue annuelle** calée sur le calendrier des standards :
   - raffinements ODD (mars) ;
   - classification de la Banque mondiale (1er juillet) ;
   - SH 2028 (01/01/2028) ;
   - COFOG révisée (2027 ou 2028) ;
   - CITE révisée (2027) ;
   - CSA 2.1 et CITP révisée (dates à confirmer).
3. **Correspondance avec la CSA** maintenue pour tout nouveau thème (obligatoire, contrôlée par le script).

### R10. Vérification de couverture

**R10.1 Domaines demandés par le porteur.** Chaque ligne est contrôlée par le script : l'identifiant doit exister dans l'arbre. La couche figure entre parenthèses.

| Domaine demandé | Nœuds de l'arborescence (couche) | Contrôle |
|---|---|---|
| Conflits armés depuis l'époque précoloniale | `histoire.conflits-guerres.guerres-precoloniales` (hist+conn), `histoire.conflits-guerres.conquete-resistances` (hist+conn), `histoire.conflits-guerres.conflits-depuis-2003` (hist+conn), `gouvernance.conflits-violences` (stat+conn) | ✔ |
| Épidémies et fléaux (y c. ravageurs agricoles) | `sante.maladies-transmissibles.maladies-epidemiques` (stat), `crises.urgences-sanitaires` (stat), `histoire.epidemies-fleaux` (hist+conn), `agriculture.cultures.ravageurs-maladies-cultures` (stat), `agriculture.elevage.sante-animale` (stat) | ✔ |
| Religions | `culture.religion` (stat+conn), `culture.religion.spiritualites-traditionnelles` (stat+conn), `culture.religion.histoire-religieuse` (stat+conn) | ✔ |
| Mortalité (région, âge, sexe, cause) | `population.mortalite` (stat), `sante.etat-sante.causes-deces` (stat), `sante.etat-sante.mortalite-infanto-juvenile` (stat), `sante.sante-reproductive.mortalite-maternelle` (stat) | ✔ |
| Natalité et fécondité | `population.natalite-fecondite` (stat) | ✔ |
| Économie | `economie` (stat), `finances` (stat), `echanges` (stat) | ✔ |
| Géographie | `territoire` (stat), `territoire.geographie-physique` (stat) | ✔ |
| Philosophie et pensée | `pensee.philosophie` (conn), `pensee.pensee-politique` (conn) | ✔ |
| Arts | `culture.arts-industries-culturelles` (stat+conn) | ✔ |
| Musique (rumba) | `culture.musique` (stat+conn), `culture.patrimoine.patrimoine-immateriel` (stat+conn) | ✔ |
| Cuisine et alimentation | `culture.cuisine-alimentation` (stat+conn), `agriculture.securite-alimentaire` (stat), `conditions-vie.consommation-menages` (stat) | ✔ |
| Cultures et traditions | `culture.traditions` (conn) | ✔ |
| Gouvernements et institutions (chefs d'État, gouverneurs) | `gouvernance.gouvernements-dirigeants.chefs-etat` (conn), `gouvernance.gouvernements-dirigeants.gouverneurs-provinces` (conn), `gouvernance.institutions-elections` (stat+conn), `histoire.periode-coloniale.administration-coloniale` (hist+conn) | ✔ |
| Histoire | `histoire` (hist+conn) | ✔ |
| Histoire des peuples (origines, migrations, royaumes) | `histoire.peuples-origines` (hist+conn), `histoire.peuples-origines.migrations-historiques` (hist+conn), `histoire.royaumes-etats` (hist+conn) | ✔ |
| Esclavage et traites | `histoire.traites` (hist+conn) | ✔ |
| Colonisation | `histoire.periode-coloniale` (hist+conn), `histoire.conflits-guerres.conquete-resistances` (hist+conn), `histoire.economie-historique.economie-coloniale` (hist+conn) | ✔ |
| Guerres mondiales | `histoire.conflits-guerres.guerres-mondiales` (hist+conn) | ✔ |
| Guerre froide | `histoire.conflits-guerres.guerre-froide` (hist+conn) | ✔ |
| Minerais (cobalt, coltan, cuivre, or) | `mines.production-miniere` (stat), `mines.production-miniere.cobalt` (stat), `mines.production-miniere.etain-tantale-tungstene` (stat), `territoire.geographie-physique.sols-geologie` (stat), `histoire.economie-historique.histoire-miniere-industrielle` (hist+conn) | ✔ |
| Cartographie | `territoire.cartographie` (conn) | ✔ |
| Fleuves et hydrographie | `territoire.geographie-physique.hydrographie` (stat), `environnement.ressources-eau` (stat), `transports.fluvial-lacustre` (stat) | ✔ |
| Énergie (Inga) | `energie` (stat), `energie.electricite.inga` (stat) | ✔ |
| Terres et foncier | `territoire.occupation-sols.foncier` (stat), `agriculture.structures-agricoles.foncier-agricole` (stat), `groupes.peuples-autochtones.autochtones-droits-fonciers` (stat) | ✔ |
| Agriculture | `agriculture` (stat) | ✔ |
| Industrie | `economie.industrie-construction` (stat) | ✔ |
| Éducation | `education` (stat) | ✔ |
| Sciences et technologie (savoirs anciens, recherche, innovation) | `science` (stat), `science.savoirs-techniques` (hist+conn), `science.histoire-sciences` (hist+conn) | ✔ |
| Numérique et télécoms | `numerique.telecommunications` (stat), `numerique.usages-numeriques` (stat) | ✔ |
| Culture et patrimoine, musées, langues | `culture.patrimoine` (stat+conn), `culture.musees-collections` (stat+conn), `culture.langues` (stat+conn) | ✔ |
| Sport | `culture.sport` (stat+conn) | ✔ |
| Diaspora et migrations | `migrations` (stat) | ✔ |
| Justice et sécurité | `gouvernance.justice` (stat), `gouvernance.securite-criminalite` (stat) | ✔ |
| Droits humains | `gouvernance.droits-humains` (stat) | ✔ |
| Genre, enfance, handicap, jeunesse | `groupes.genre` (stat), `groupes.enfance` (stat), `groupes.handicap` (stat), `groupes.jeunesse` (stat) | ✔ |
| Urbanisme (Kinshasa), logement | `habitat.kinshasa` (stat), `habitat.urbanisation` (stat), `habitat.logement` (stat) | ✔ |
| Eau et assainissement | `habitat.eau-potable` (stat), `habitat.assainissement-hygiene` (stat) | ✔ |
| Médias | `numerique.medias` (stat) | ✔ |
| Tourisme | `economie.tourisme` (stat) | ✔ |
| Biodiversité et bassin du Congo | `environnement.biodiversite` (stat+conn), `environnement.bassin-congo` (stat) | ✔ |
| Transports fluviaux | `transports.fluvial-lacustre` (stat) | ✔ |
| Commerce informel | `economie.commerce-interieur.commerce-informel` (stat), `echanges.commerce-transfrontalier-informel` (stat) | ✔ |
| Prix des marchés | `economie.prix.prix-marches` (stat) | ✔ |
| Finances publiques | `finances.budget-etat` (stat), `finances.fiscalite` (stat), `finances.dette-publique` (stat) | ✔ |
| Aide au développement (IATI, OCDE CRS) | `finances.aide-exterieure` (stat) | ✔ |
| Économie informelle (secteur informel, enquête 1-2-3, transfrontalier) | `travail.emploi-informel` (stat), `travail.emploi-informel.unites-informelles` (stat), `economie.commerce-interieur.commerce-informel` (stat), `echanges.commerce-transfrontalier-informel` (stat) | ✔ |
| Diaspora (effectifs, transferts de fonds, pays d'accueil) | `migrations.diaspora.diaspora-effectifs` (stat), `migrations.diaspora.transferts-fonds` (stat), `migrations.diaspora.diaspora-engagement` (stat) | ✔ |
| Lacs (Tanganyika, Kivu et méthane, Albert, Édouard, Mai-Ndombe, Tumba) | `environnement.ressources-eau.grands-lacs` (stat), `territoire.geographie-physique.hydrographie` (stat), `mines.hydrocarbures.gaz-methane-kivu` (stat) | ✔ |
| Élections | `gouvernance.institutions-elections.elections` (stat+conn), `histoire.independance-apres.elections-historiques` (hist+conn) | ✔ |
| Rébellions | `histoire.conflits-guerres.rebellions-secessions` (hist+conn), `gouvernance.conflits-violences` (stat+conn) | ✔ |
| Changements de régime | `histoire.independance-apres.changements-regime` (hist+conn), `gouvernance.gouvernements-dirigeants.chefs-etat` (conn) | ✔ |
| Armées et sécurité | `gouvernance.defense-securite` (stat+conn), `gouvernance.securite-criminalite` (stat) | ✔ |
| Volcans et risques naturels (Nyiragongo, séismes) | `crises.catastrophes.volcans-seismes` (stat+conn), `crises.reduction-risques` (stat) | ✔ |
| Faune et parcs (gorilles, okapi, braconnage) | `environnement.biodiversite.especes-emblematiques` (stat+conn), `environnement.biodiversite.aires-protegees` (stat+conn), `environnement.biodiversite.braconnage-commerce-faune` (stat+conn), `economie.tourisme.ecotourisme` (stat) | ✔ |
| Monnaie et inflation historique (zaïre, hyperinflation, franc congolais) | `histoire.economie-historique.monnaies-historiques` (hist+conn), `histoire.economie-historique.inflation-historique` (hist+conn), `finances.monnaie-change` (stat), `economie.prix.ipc` (stat) | ✔ |
| Inclusion financière et mobile money | `finances.banques-inclusion.monnaie-electronique` (stat), `finances.banques-inclusion` (stat) | ✔ |
| Dette publique | `finances.dette-publique` (stat) | ✔ |
| Corruption et gouvernance | `gouvernance.corruption-transparence` (stat), `mines.recettes-transparence.itie` (stat) | ✔ |
| Liberté de la presse et coupures d'Internet | `gouvernance.droits-humains.libertes-fondamentales` (stat), `numerique.medias.securite-journalistes` (stat), `numerique.telecommunications.coupures-internet` (stat) | ✔ |
| Sécurité alimentaire (IPC) et nutrition | `agriculture.securite-alimentaire.insecurite-alimentaire-aigue` (stat), `sante.sante-enfant-nutrition.malnutrition` (stat) | ✔ |
| Travail des enfants (mines) | `travail.travail-enfants-force` (stat), `mines.tracabilite-diligence.travail-enfants-mines` (stat) | ✔ |
| Violences basées sur le genre | `groupes.genre.violences-basees-genre` (stat) | ✔ |
| Villes et urbanisation (Kinshasa, Lubumbashi, Goma…) | `habitat.urbanisation.grandes-villes` (stat), `habitat.kinshasa` (stat) | ✔ |
| Toponymie (renommages 1966-1972) | `territoire.localites-toponymie.toponymie` (stat+conn), `histoire.series-historiques.toponymie-historique` (hist) | ✔ |
| Transports (rail, routes, voies fluviales, aéroports) | `transports.ferroviaire` (stat), `transports.routier` (stat), `transports.fluvial-lacustre` (stat), `transports.aerien` (stat) | ✔ |

Remarque sur la mortalité « par région, âge, sexe, cause » : la région, l'âge, le sexe et la cause ne sont **pas des thèmes** mais des **dimensions** de l'agrégat. Ce sont respectivement le territoire (P-codes), `CL_AGE`, `CL_SEX` et la CIM (R4), dans le modèle du rapport 01. L'arbre ne les duplique donc pas.

**R10.2 Ce qu'un portail national de référence pourrait encore manquer** (revue critique, après ajout de tout ce qui précède) [déduit] :

| Domaine | Situation dans v0.1.0 | Proposition |
|---|---|---|
| Jeux d'argent et loteries | Absent | Ajouter `economie.jeux-argent` si une source existe (régulateur, recettes fiscales) |
| Consommation et protection des consommateurs | Partiel (prix, dépenses des ménages) | Sous-thème `economie.prix.protection-consommateurs` plus tard |
| Drogues et stupéfiants | Partiel (`sante.maladies-non-transmissibles.facteurs-risque`, `gouvernance.securite-criminalite.infractions`) | Garder ainsi ; l'ICCS couvre les infractions liées aux drogues |
| Espace et observation de la Terre | Partiel (`territoire.cartographie.imagerie-teledetection`) | Suffisant |
| Météorologie (réseau de stations, données quotidiennes) | Partiel (`environnement.climat`) | Les données quotidiennes vont dans R2 ; agrégats dans D1 |
| Archéologie | Partiel (`histoire.peuples-origines.peuplement-ancien`, `culture.patrimoine.monuments-sites`) | Sous-thème dédié si un inventaire de sites existe |
| Aménagement du territoire, zones économiques spéciales | Partiel (`habitat.urbanisation.planification-urbaine`) | `territoire.amenagement` si nécessaire |
| Uranium et nucléaire (Shinkolobwe, réacteur TRICO) | Partiel (`histoire.economie-historique.histoire-miniere-industrielle`, `science.histoire-sciences.jalons-scientifiques`, `histoire.conflits-guerres.guerres-mondiales`) | Suffisant (couches histoire et connaissance) |
| Chasse et viande de brousse | Partiel (`agriculture.produits-forestiers.pfnl`, `environnement.biodiversite.braconnage-commerce-faune`) | Suffisant |
| Migrations climatiques | Partiel (`migrations.deplacements-forces`, `crises.catastrophes`) | Étiquette transversale « climat » |
| Personnalités (artistes, sportifs, dirigeants, penseurs) | Couche connaissance, répartie entre les thèmes | **Type d'entité « personne » du graphe** (missions 11-12), pas une branche de l'arbre |
| Généalogie, patronymes, données nominatives | **Exclus volontairement** | Données personnelles : hors périmètre (mission juridique 06) |
| Décomptes ethniques | **Exclus volontairement** | Conformément au cadrage ; seules les aires culturelles et linguistiques au titre du patrimoine |

---

## 4. Risques et points d'attention

1. **Taxonomie trop riche et rubriques vides** : 528 sous-thèmes pour un MVP d'une trentaine d'indicateurs. *Parade* : n'afficher que les nœuds actifs (R1.5), tout en publiant l'arbre complet dans l'API.
2. **Licences restrictives** :
   - CIM-11 (**CC BY-ND 3.0 IGO**, pas de traduction ni de correspondance sans accord) [doc + extrait] ;
   - ISO 639-3 (pas de redistribution de la liste) [doc] ;
   - SH de l'OMD et ISO 3166 (conditions **non vérifiées**).
   - Ces contraintes touchent directement le multilinguisme (lingala, swahili).
3. **Versions mouvantes** : CSA 2.1, CITI 4 → 5 (l'INS est encore en NAEMA rév.1 et donc en CITI 4), CPC 3.0, SH 2028, COFOG, CITE et CITP révisées. *Parade* : nomenclatures versionnées et correspondances (R4).
4. **Écart avec le prototype** : noms des bases en anglais et pauvreté rangée dans `economy` (R6). C'est un petit chantier de migration locale, à faire avant toute création de base distante.
5. **Thèmes sensibles** (R8) : risques d'image, juridiques et de sécurité des personnes.
6. **Confusion DEGURBA / urbain-rural national** dans les désagrégations (§2.3).
7. **Dimensionnement D1** : les sources granulaires (DHIS2, commerce SH6, événements, rasters) dépasseraient 10 Go si on les chargeait telles quelles (R5.2).
8. **Concurrence ou doublon avec odd-dashboard.cd** : deux plateformes pourraient publier des chiffres différents (R7.4).
9. **Vérifications incomplètes** : IBGE (403), UNdata (JavaScript), site de l'INS (DNS), documents des VNR (403 ou délai dépassé), pages de téléchargement des classifications de l'UNSD (403), page ISO (403). Les lignes concernées sont marquées [extrait] ou [non vérifié].
10. **Chiffres ODD de la contextualisation** (38 cibles et 58 indicateurs ; 37 et 62 pour Kinshasa) : vus seulement en extrait, avec des écarts entre sources.

---

## 5. Questions ouvertes

1. **Valider la liste des 25 domaines** avec le porteur du projet, et idéalement avec l'INS et l'OCDD, avant de geler la v1.0.0 (les slugs deviennent alors immuables).
2. **Renommer les bases du prototype** (`health` → `sante`, `economy` → `economie`) et créer `social` : faut-il le faire maintenant ? Existe-t-il déjà une base distante ? (Non vérifié : la mission n'a rien exécuté à distance.)
3. **Thème principal des indicateurs frontières** (mortalité, nutrition, sécurité alimentaire, WASH à l'école) : faut-il valider la règle « la CSA tranche » ?
4. **Traduction en lingala et en swahili** des 711 libellés : par qui, avec quel glossaire, et faut-il une validation par des locuteurs des quatre langues nationales ?
5. La **CSA 2.1** a-t-elle été adoptée en mars 2026 ? À lire : E/CN.3/2026/35.
6. Le **VNR 2026** concerne-t-il la RDC ? Il faut récupérer les textes des VNR 2020 et 2023, inaccessibles pendant la mission.
7. **Nomenclatures réellement utilisées par l'INS et les ministères** : version COICOP de l'IPC, branches des comptes nationaux (NAEMA rév.1 ?), version de la CIM dans le système d'information sanitaire, nomenclature douanière de la DGDA.
8. **Conditions de réutilisation** du SH (OMD) et de l'ISO 3166-2 (OBP) pour un portail public.
9. **Partenariat ODD** avec l'OCDD et l'École de santé publique de Kinshasa (odd-dashboard.cd) : faut-il les contacter ?
10. Faut-il un **comité éditorial** pour les thèmes `sensible`, avec quelle composition ?
11. **Couverture réelle des indicateurs ODD pour la RDC** dans la base de l'UNSD (nombre d'indicateurs ou de séries distincts) : à mesurer lors d'une extraction ETL unique et ponctuelle, pas en temps réel.

---

## 6. Sources

**Lues (pages officielles ou réponses d'API)**
- https://unstats.un.org/unsd/classifications/CSA2 — lue
- https://unstats.un.org/unsd/classifications/CSA2/CSA2_22Dec2023.pdf — lue (texte extrait localement par `pdftotext`)
- https://unstats.un.org/unsd/classifications/CSA2/CSA21 — lue
- https://unstats.un.org/sdgs/iaeg-sdgs/tier-classification — lue
- https://unstats.un.org/sdgs/indicators/indicators-list/ — lue
- https://unstats.un.org/sdgapi/v1/sdg/Series/Data?areaCode=180&pageSize=1 — réponse API (requête de métadonnées unique)
- https://unstats.un.org/unsd/methodology/m49/ — lue
- https://sdmx.org/sdmx_cdcl/ — lue
- https://datahelpdesk.worldbank.org/knowledgebase/articles/906519-world-bank-country-and-lending-groups — lue
- https://icd.who.int/docs/icd-api/license — lue
- https://www.fao.org/statistics/caliper/classifications/fcl/en — lue
- https://www.fao.org/statistics/methods-and-standards/agriculture/en — lue
- https://iso639-3.sil.org/code_tables/download_tables — lue
- https://ich.unesco.org/fr/RL/la-rumba-congolaise-01711 — lue
- https://open-sdg.org/ — lue ; https://open-sdg.org/community — lue
- https://open-sdg.readthedocs.io/en/latest/ — lue ; …/data-format/ — lue ; …/glossary/ — lue
- https://github.com/open-sdg/open-sdg-data-starter — lue ; …/tree/develop/data — lue
- https://odd-dashboard.cd/ — lue ; https://odd-dashboard.cd/reporting-status/ — lue
- https://www.insee.fr/fr/plan-du-site/navigation/theme — lue ; https://www.insee.fr/fr/statistiques?debut=0 — lue (partielle) ; https://www.insee.fr/fr/information/2408172 — lue
- https://ec.europa.eu/eurostat/web/main/data/statistical-themes — lue ; https://ec.europa.eu/eurostat/web/main/data/database — lue (partielle)
- https://caid.cd/mkengela/RAPPORT-RGE.pdf — lue (INS, *Recensement général des entreprises 2019*, texte extrait localement)
- Documents internes : `docs/01-etat-des-lieux/01-modeles-statistiques.md`, `02-plateforme-cloudflare.md`, `04-geographie-territoire.md`, `wrangler.jsonc`, `etl/rdcdata_etl/config.py` — lus

**Inaccessibles**
- https://hlpf.un.org/countries/democratic-republic-of-the-congo — 403
- https://hlpf.un.org/sites/default/files/vnrs/2023/VNR%202023%20DRC%20Main%20Message.pdf — 403
- https://www.undp.org/fr/node/594256 — 403
- https://planipolis.iiep.unesco.org/sites/default/files/ressources/congo_dr_vnr_2023_fre.pdf — connexion interrompue
- https://planipolis.iiep.unesco.org/sites/default/files/ressources/congo_dr_vnr_2020.pdf — connexion interrompue
- https://sustainabledevelopment.un.org/content/documents/26296VNR_2020_DRC_Report_French.pdf — redirection 308 vers la page d'accueil de sdgs.un.org
- https://www.ibge.gov.br/estatisticas/todos-os-produtos-estatisticas.html?lang=pt-BR — 403 ; https://www.ibge.gov.br/casabrasil/areas/pesquisas-e-indicadores.html — 403 ; https://www.ibge.gov.br/en/statistics/multi-domain/living-conditions-poverty-and-inequality — 403 ; anda.ibge.gov.br — DNS
- https://data.un.org/ — contenu non rendu (JavaScript)
- https://unstats.un.org/unsd/classifications/Econ/isic et https://unstats.un.org/unsd/classifications/Econ — contenu non rendu ; https://unstats.un.org/unsd/classifications/Econ/download — 403
- https://www.iso.org/iso-3166-country-codes.html — 403
- https://icd.who.int/en/docs/ICD11_Fact_Sheet_2026.pdf — 404
- https://ins.cd/ — DNS
- https://www.insee.fr/fr/information/7493703 — 404

**Vues seulement en extrait de moteur de recherche (à confirmer)**
- ISIC rév.5 : https://unstats.un.org/unsd/classifications/Econ/Download/In%20Text/ISIC5_Intro_11Mar2024.pdf ; https://unstats.un.org/UNSDWebsite/statcom/session_54/documents/BG-3j-ISIC-Rev5-E.pdf
- CITI rév.4 en français : https://unstats.un.org/unsd/classifications/Econ/Download/In%20Text/ISIC_Rev_4_publication_French.pdf
- CPC 3.0 : https://unstats.un.org/unsd/classifications/Econ/Download/In%20Text/CPC_Ver_3.0_Introduction.pdf ; https://unstats.un.org/unsd/classifications/Family/Detail/2100
- COFOG : https://unstats.un.org/unsd/classifications/cofog/revision ; https://unstats.un.org/unsd/classifications/Workshops/AddisAbaba2026/Session5-Other%20economic%20classifications%20(COFOG).pdf
- COICOP 2018 : https://digitallibrary.un.org/record/4005292 ; INSEE https://www.insee.fr/fr/information/2493507 et https://www.insee.fr/fr/information/8675839
- SH 2028 : https://www.wcoomd.org/en/topics/nomenclature/instrument-and-tools/hs-nomenclature-2028-edition.aspx ; https://www.wcoomd.org/en/media/newsroom/2026/january/hs-2028-amendments-adapting-the-harmonized-system-to-global-priorities-and-trade-evolution.aspx
- CITP-08 : https://ilostat.ilo.org/fr/methods/concepts-and%20definitions/classification-occupation/ ; https://isco.ilo.org/en/isco-08
- CITE : https://isced.uis.unesco.org/data-mapping/ ; https://isced.uis.unesco.org/about
- CIM-11 : https://icd.who.int/en/docs/ICD11-license.pdf ; https://www.who.int/standards/classifications/who-fic-interoperability-hub
- FAO, conditions : https://www.fao.org/contact-us/terms/db-terms-of-use
- SDMX et ODD : https://unstats.un.org/sdgs/files/SDG-DSD-Guidelines.pdf ; https://sdmx.org/?p=7268
- AFRISTAT : https://www.afristat.org/contenu/pdf/afristat/NAEMA_NOPEMA_rev1_ajour.pdf
- ICCS : https://unodc.org/unodc/en/data-and-analysis/statistics/iccs.html
- FCS UNESCO 2009 : https://uis.unesco.org/sites/default/files/documents/unesco-framework-for-cultural-statistics-2009-fr.pdf
- Patrimoine mondial RDC : https://whc.unesco.org/fr/etatsparties/CD/
- VNR et contextualisation : https://acp.cd/economie/rdc-presentation-a-lonu-du-rapport-de-lexamen-national-volontaire-des-odd/ ; https://www.undp.org/fr/node/221711 ; https://www.undp.org/fr/node/221626 ; https://res.cloudinary.com/dvmrtjjay/image/upload/v1710309647/RapportNationalContextualisationPriorisationRDC_ozkbux.pdf
- Commission de statistique, 57ᵉ session : https://digitallibrary.un.org/record/4109670
- IBGE : https://www.ibge.gov.br/institucional/atuacao-ibge.html ; https://biblioteca.ibge.gov.br/visualizacao/periodicos/223/relatorio_gestao_2024.pdf
- INS, Annuaire statistique 2020 : https://www.undp.org/fr/node/222216
