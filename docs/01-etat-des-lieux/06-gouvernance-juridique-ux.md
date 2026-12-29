# 06 — Gouvernance des données, cadre juridique, qualité et UX des portails modernes

> Mission 06 de l'état des lieux de rdcdata.org. Rédigé le 2026-12-28.
> Convention : **[confirmé]** = vérifié dans la page officielle citée (lue pendant cette mission) ;
> **[secondaire]** = vu seulement dans une source secondaire (presse, cabinet, résultat de recherche) ;
> **[déduit]** = inférence de l'auteur, non vérifiée ; **[mesuré]** = mesure faite pendant cette mission.
> Ce document n'est pas un avis juridique. Les points juridiques marqués « à valider » doivent être revus
> par un juriste congolais avant la mise en ligne publique.

---

## 1. Résumé

1. **Licences** : le portail doit gérer la licence **par jeu de données**, avec cinq classes (ouverte, partage à l'identique, non commerciale, contractuelle, inconnue). CC BY 4.0 et CC BY 3.0 IGO permettent la republication. L'ODbL impose de publier sous ODbL toute base dérivée. ACLED et DHS ne sont **pas** des données ouvertes : ACLED n'autorise que des produits « transformatifs » non commerciaux, et DHS interdit de redistribuer les microdonnées.
2. **Droit congolais** : une **ordonnance-loi n° 26/015 portant organisation de l'activité statistique** (95 articles, septembre 2026, ratifiée par le Sénat le 21/10/2026) fait de l'INS l'« Autorité statistique principale ». Son texte officiel n'a pas été trouvé en ligne. Le **Code du numérique** (ordonnance-loi n° 23/010 du 13/03/2023) encadre les données personnelles : déclaration préalable, données ethniques « sensibles », transferts hors RDC.
3. **Qualité** : adopter une charte courte qui s'appuie sur les Principes fondamentaux de l'ONU et sur le Code de bonnes pratiques européen. Le modèle stocke chaque observation de façon **bitemporelle** (période × millésime), avec un **drapeau SDMX CL_OBS_STATUS v2.3** et une **provenance PROV-O** (fichier brut sha256 → exécution ETL → observation).
4. **Validation** : **pandera** dans l'ETL et **Frictionless** sur les paquets publiés. Great Expectations est trop lourd pour le MVP.
5. **PDF** : triage, puis extraction (pdfplumber ou Camelot pour les PDF texte, Docling pour les scans), puis **revue humaine obligatoire**. Chaque cellule garde sa trace : document, page, tableau, ligne, colonne et boîte englobante.
6. **UX** : s'inspirer d'OWID (page indicateur : graphique, carte, tableau, téléchargement, citation, « à savoir ») et de l'INSEE ou de l'ONS (page territoire). Le code d'OWID **n'est plus sous licence MIT** et ne peut pas être réutilisé.
7. **Contexte RDC** : environ 20 à 30 % d'internautes, données mobiles chères, 4G partielle. Cela impose un **budget de performance strict** : ≤ 100 Ko compressés pour une page sans carte, cartes en SVG rendues côté serveur, MapLibre seulement à la demande, PWA hors ligne.
8. **Pile front recommandée** : **Astro** (rachat de l'équipe par Cloudflare en janvier 2026, îlots sans JS par défaut, i18n intégrée, adaptateur Workers) + **Observable Plot** pour les graphiques + **MapLibre + PMTiles sur R2** pour les cartes avancées.

---

## 2. Constats détaillés

### 2.1 Juridique — licences des sources et compatibilité

#### 2.1.1 Les licences rencontrées

| Licence / conditions | Republication | Usage commercial par les tiers | Obligations clés | Source |
|---|---|---|---|---|
| **CC BY 4.0** | Oui | Oui | Créditer (créateur, mention de copyright, licence, avertissement, lien « si raisonnablement possible ») ; **indiquer les modifications** ; ne pas ajouter de restrictions ni de mesures techniques (§2(a)(5)(B)). Les droits *sui generis* sur les bases de données sont couverts (§4) **[confirmé]** | https://creativecommons.org/licenses/by/4.0/legalcode |
| **CC BY 3.0 IGO** | Oui | Oui | Mêmes obligations que CC BY ; les litiges avec une organisation intergouvernementale se règlent par médiation puis arbitrage (règles CNUDCI par défaut). CC la présente comme une « ancienne version » et recommande la 4.0 **[confirmé]** | https://creativecommons.org/licenses/by/3.0/igo/ |
| **ODbL 1.0** | Oui | Oui | Attribution ; **partage à l'identique** : toute « Derivative Database » utilisée publiquement doit être sous ODbL (§4.4). Un « Produced Work » (image, graphique) ne demande qu'une mention (§4.3). Créer un Produced Work ne crée pas de base dérivée (§4.5(b)). Si un Produced Work issu d'une base dérivée est publié, il faut offrir la base dérivée, ou le moyen de la recréer, en format lisible par machine (§4.6) **[confirmé]** | https://opendatacommons.org/licenses/odbl/1-0/ ; https://opendatacommons.org/licenses/odbl/summary/ |
| **Licences HDX** | Selon la licence | Selon la licence | HDX propose CC BY-IGO, CC BY, CC BY-SA, ODbL, ODC-BY, PDDL, CC0, « Multiple Licenses » et « Other ». **Aucune option non commerciale** n'existe dans la liste **[confirmé]** | https://docs.humdata.org/about/data-licenses |
| **Banque mondiale (Data Catalog)** | Oui | Oui | **CC BY 4.0 par défaut**. Certaines exceptions sont étiquetées : ODbL quand le fournisseur l'exige, *Microdata Research License* (recherche seulement), licences externes ou sur mesure **[confirmé]** | https://datacatalog.worldbank.org/public-licenses |
| **OMS (compilations de données)** | Oui, « à des fins de santé publique » | **Non** : pas de vente ni de promotion commerciale | Citer l'OMS, le titre, l'année, la **date d'accès** et les pays ayant fourni les données. Seules des modifications de style minimes sont permises sans autorisation écrite **[confirmé]** | https://www.who.int/about/policies/publishing/data-policy/terms-and-conditions |
| **ACLED (EULA du 8/7/2025)** | **Seulement des produits « transformatifs »**, qui ne permettent pas de reconstituer les données | **Non** sans licence commerciale | Pas d'accès direct aux données sous licence, y compris via un tableau de bord ; pas de **produit concurrent** (§11) ; pas de *scraping* ; pas d'usage pour l'entraînement d'IA sans accord écrit (§7.1). Attribution visible sur chaque visuel avec lien, **date d'accès** et **filtres appliqués** ; logo ACLED interdit **[confirmé]** | https://acleddata.com/eula ; https://acleddata.com/attributionpolicy |
| **DHS Program** | Microdonnées : **non** (« re-distribution of any DHS micro-level data, either directly or within any tool/dashboard, is not permitted »). Indicateurs agrégés publiés : conditions **non vérifiées** | ? | Accès accordé pour la recherche ; copie des publications à envoyer au programme. **Pages officielles inaccessibles (HTTP 403)** pendant la mission : ce qui précède vient d'extraits de recherche **[secondaire]** | https://dhsprogram.com/data/terms-of-use.cfm (403) ; https://dhsprogram.com/data/dataset_admin/login_main.cfm (extrait de recherche) |
| **Gapminder** | Oui | Oui | CC BY 4.0, avec une mention imposée : « FREE TO USE! CC-BY GAPMINDER.ORG », ou « Based on free material from GAPMINDER.ORG, CC-BY LICENSE » pour du contenu modifié **[confirmé]** | https://www.gapminder.org/free-material/ |
| **CC BY-NC (générique)** | Oui, pour un usage non commercial | **Non** | Non vérifié dans le texte de la licence pendant cette mission. À traiter comme la classe NC ci-dessous **[déduit]** | — |

#### 2.1.2 Compatibilité pour un portail qui **combine** des données

- **CC BY + CC BY-IGO + ODC-BY + CC0/PDDL** : on peut les combiner sans conflit. Il faut garder **toutes** les attributions et indiquer les modifications. La compilation peut être publiée sous CC BY 4.0 si chaque composant reste crédité **[déduit des textes ci-dessus]**.
- **ODbL dans une base combinée** : si rdcdata intègre un contenu ODbL dans une base qu'il publie (téléchargement en masse, API), **cette base dérivée doit être sous ODbL** (§4.4) **[confirmé]**. En revanche, un graphique ou une carte est un *Produced Work* : il suffit d'une mention **[confirmé]**. Conséquence de conception **[déduit]** : on ne fusionne **jamais** des observations ODbL avec des observations CC BY dans un même fichier téléchargeable. On publie des distributions séparées par source, et la licence de chaque fichier est calculée automatiquement.
- **Non commercial (CC BY-NC, conditions OMS, ACLED)** : rdcdata peut afficher ces données s'il reste non commercial. Mais il **ne peut pas les relicencier** sous CC BY, et ces données ne doivent pas entrer dans le téléchargement global « ouvert » **[déduit]**. Pour ACLED, les règles « transformatif » et « non reconstituable » excluent la republication événement par événement. Seuls des agrégats (par exemple le nombre d'événements par province et par mois) sont envisageables, et encore faudrait-il vérifier qu'ils ne permettent pas de reconstruire les données. Il serait prudent d'obtenir une **confirmation écrite d'ACLED** **[déduit]**.
- **Clause « produit concurrent » d'ACLED (§11)** : un portail qui offre une API de données de conflit pourrait être vu comme concurrent **[déduit]**. Risque à traiter avant toute ingestion d'ACLED.
- **CC BY interdit d'ajouter des restrictions (§2(a)(5)(B))** : les conditions d'utilisation de rdcdata ne doivent pas restreindre la réutilisation des données CC BY qu'il republie. Par exemple, pas d'interdiction générale de l'usage commercial **[confirmé pour la règle ; application déduite]**.

#### 2.1.3 Comment les références montrent l'attribution

- **Our World in Data** : chaque page de graphique a une section « Sources » par fournisseur, avec date de récupération, lien et citation. Elle a aussi « How to cite » (citation de la page et des données) et « Reuse » (CC BY 4.0 pour ce qu'OWID produit, licences tierces pour le reste). Le téléchargement est un ZIP qui contient un **CSV, des métadonnées JSON et un README** **[confirmé]** — https://ourworldindata.org/grapher/life-expectancy ; https://ourworldindata.org/faqs
- **Creative Commons** recommande le format **TASL** (Title, Author, Source, License) **[confirmé, mention brève]** — https://creativecommons.org/use-remix/attribution/

#### 2.1.4 Droit congolais de la statistique

- **Texte en vigueur (nouveau)** : **Ordonnance-loi n° 26/015 portant organisation de l'activité statistique en RDC**.
  - Date : la plupart des sources donnent le **7 septembre 2026** ; l'ACP écrit « n° 26-015 du 17 septembre 2026 ». **Divergence à lever avec le Journal officiel**.
  - Le texte compte **95 articles**. Il a été lu à la télévision nationale le 11/09/2026. Le Sénat a ratifié à l'unanimité le 21/10/2026, puis le Président a promulgué la loi de ratification. La loi d'habilitation est la n° 26-030 du 27/07/2026 (art. 4), avec l'art. 129 de la Constitution **[secondaire, presse congolaise, dont l'agence officielle ACP]**.
  - **Contenu rapporté** :
    - principes : indépendance professionnelle, impartialité, objectivité, transparence, qualité, confidentialité ;
    - **secret statistique** : les données individuelles ne peuvent pas servir à des contrôles ou à des sanctions, et sa violation est sanctionnée ;
    - régimes d'élaboration, de production, de **diffusion** et d'archivage des statistiques officielles ;
    - recensements d'intérêt national ;
    - « Autorité statistique » : tout organisme chargé par la loi d'une mission statistique ; **l'INS est l'« Autorité statistique principale »** ;
    - **visa statistique** délivré par l'INS ;
    - **Conseil national** présidé par le ou la Première ministre ;
    - mise en conformité avec les Principes fondamentaux de l'ONU et la **Charte africaine de la statistique (4/2/2009)** ;
    - dispositions transitoires : les bases et nomenclatures existantes restent valides ;
    - remplace pour l'essentiel le **décret n° 10/05 du 11/02/2010** relatif au Système statistique national.
  - Sources : https://acp.cd/nation/promulgation-de-la-loi-portant-organisation-de-lactivite-statistique-en-rdc/ ; https://acp.cd/nation/le-president-tshisekedi-fixe-les-conditions-dorganisation-de-lactivite-statistique-en-rdc/ ; https://www.congoquotidien.com/2026/10/22/senat-ratifie-reforme-statistique/ ; https://decrypt-eco.net/2026/09/13/rdc-tshisekedi-signe-la-reforme-statistique-42-ans-apres-le-dernier-recensement/ ; https://www.opinion-info.cd/politique/2026/09/12/rdc-felix-tshisekedi-signe-lordonnance-loi-qui-reorganise-la-production-des
  - **Le texte intégral (Journal officiel) n'a pas été trouvé en ligne.** On ne connaît donc pas les dispositions sur la diffusion, l'accès, la réutilisation, la gratuité ou une éventuelle licence des statistiques officielles.
- **Statut de l'INS** : décret n° 09/45 du 03/12/2009 fixant les statuts de l'INS, établissement public à caractère scientifique et technique. Son art. 4, point 5, lui donne pour mission de « publier et de diffuser, sous réserve de l'intérêt national, les résultats de ses travaux ». Le décret ne contient **aucune clause de licence ou de réutilisation** **[confirmé, texte lu]** — https://www.paris21.org/sites/default/files/RDC_DECRET_CREATION_INS.PDF. Texte historique : ordonnance 78-397 du 3/10/1978 créant l'INS — https://www.leganet.cd/Legislation/Droit%20administratif/Urbanismevoiries/Div/O.78.397.03.10.1978.htm (référencé, non lu).
- **Droit d'auteur** : ordonnance-loi n° 86-033 du 5 avril 1986 sur les droits d'auteur et droits voisins (référencée sur WIPO Lex). Selon une source secondaire (Wikimedia Commons), son **art. 28 exclut les actes officiels** de la protection, mais **pas les autres publications gouvernementales** **[secondaire, non vérifié]** — https://www.wipo.int/wipolex/en/legislation/details/7511 ; https://c.enwp.org/wiki/Commons:FOP_DRC. Conséquence **[déduit]** : les rapports PDF de l'INS (mise en forme, analyses) sont sans doute protégés. Les **chiffres bruts** pourraient ne pas l'être, mais ce point n'est pas établi en droit congolais. Une **convention écrite avec l'INS** reste la voie sûre.

#### 2.1.5 Protection des données personnelles en RDC — Code du numérique

Texte lu : reproduction intégrale de l'**ordonnance-loi n° 23/010 du 13 mars 2023 portant Code du numérique**, publiée par droitnumerique.cd. Ce n'est **pas** le Journal officiel ; la publication au JO le 11/04/2023 est rapportée par des sources secondaires. URL : https://droitnumerique.cd/wp-content/uploads/2024/08/Code-du-numerique-I-RD-Congo.pdf **[confirmé sur cette copie]**. Autres copies : leganet.cd héberge une doctrine (https://www.leganet.cd/Doctrine.textes/DroitPenal/Code.numerique.2023.pdf), Refworld référence le texte (https://www.refworld.org/node/150225).

- **Définition 10 (« catégories particulières de données »)** : elle inclut les données qui révèlent « l'origine raciale ou ethnique », la santé, les mineurs, etc.
- **Livre III, Titre II « Des contenus publics »** :
  - art. 167 : définition des données publiques ;
  - art. 168 : registres publics de données ;
  - art. 169 : « Les administrations sont tenues de publier en ligne et/ou de communiquer les documents administratifs qu'elles détiennent » ;
  - art. 170 : ce droit s'applique aux documents finaux, avec des exclusions (documents stratégiques, vie privée, défense, droits de tiers).
  - Cette base légale est utile pour **demander** des tableaux à l'INS et aux ministères **[confirmé]**.
- **Livre III, Titre III « Des données personnelles »** :
  - art. 184 : champ d'application, qui couvre les traitements faits en RDC **ou à l'étranger** ;
  - art. 186 : **déclaration préalable** auprès de l'**Autorité de protection des données (APD)** ;
  - art. 187 : **autorisation préalable** pour certains traitements, dont le point 5 sur l'intérêt public, notamment « à des fins historiques, statistiques ou scientifiques » ;
  - art. 189 : dispenses de déclaration ;
  - art. 193 : conservation plus longue permise à des fins statistiques ou historiques ;
  - art. 195 : **interdiction** de traiter les données « raciales, ethniques », de santé, etc. Les exceptions incluent le point 6 (traitements en exécution des lois sur les statistiques publiques) et le point 15 (fins archivistiques, de recherche scientifique ou historique, ou statistiques) ;
  - art. 201 et 202 : **transfert vers un État tiers** seulement vers un pays au niveau de protection jugé adéquat par l'APD, ou avec son **autorisation** **[confirmé sur la copie]**.
- **Livre I** : art. 3, application aux services numériques « exercés à partir ou à destination » de la RDC ; art. 13, l'activité numérique est soumise à un régime d'autorisation, de déclaration ou d'homologation ; art. 15 et 17, listes : centres de données, hébergement d'applications, plateformes dominantes, startups congolaises, etc. **Un portail d'information non commercial n'y figure pas expressément**, mais des arrêtés peuvent compléter les listes **[confirmé ; application à rdcdata : à valider]**.
- **Statut de l'APD** : selon une source de 2026, l'APD n'était **pas encore installée en mars 2026** **[secondaire]** — https://pacmap.dev/regulation/cd-digital-code-2023. Le cabinet Lexing signale en outre un chevauchement avec la loi n° 20/017 (télécoms), dont le régulateur serait l'ARPTIC **[secondaire]** — https://lexing.be/en/news/studies-and-white-papers/protection-des-donnees-en-rdc/

**Conséquences pour rdcdata [déduit]** :
- Les **statistiques agrégées** ne sont pas des données à caractère personnel. Le contenu « patrimoine ethnique » (cartes de peuples, langues, histoire) ne concerne pas des personnes identifiables, et l'art. 195 ne s'y applique donc pas. Il faut en revanche **ne jamais publier de petites cellules** permettant de réidentifier des personnes (santé, conflits).
- Les vraies données personnelles traitées par le portail sont les journaux techniques (IP), un éventuel formulaire de contact, une lettre d'information et des comptes utilisateurs. **MVP : aucun compte, aucun cookie, mesure d'audience sans données personnelles.** Cloudflare Web Analytics affirme ne pas collecter de données personnelles **[confirmé]** — https://developers.cloudflare.com/web-analytics/about/
- Cloudflare traite hors de RDC. Si des données personnelles sont collectées (contact), l'art. 201 (transfert) s'applique. **Minimiser** reste la meilleure protection.

#### 2.1.6 Nom de domaine et mentions légales

- **rdcdata.org** : extension générique, ouverte à tous (règles PIR **non vérifiées** dans cette mission).
- **.cd** : les bureaux d'enregistrement ne s'accordent pas sur l'identité du registre (OCPT pour Gandi, « Congo Internet Management » pour SafeNames, nic.cd) **[secondaire]** — https://www.gandi.net/fr/domain/tld/cd ; https://www.safenames.net/domain-names/domain-name-regulations/cd. Enregistrer **rdcdata.cd** de façon défensive est envisageable **[déduit]**.
- **Mentions légales** : aucune disposition spécifique aux « mentions légales » d'un site non commercial n'a été repérée dans le Code du numérique. Les obligations d'information du Titre VIII (commerce électronique) visent la vente en ligne **[confirmé sur la copie, non applicable a priori]**. Bonnes pratiques recommandées : voir la recommandation R6.

### 2.2 Gouvernance et qualité

#### 2.2.1 Référentiels

- **Principes fondamentaux de la statistique officielle (ONU)**, approuvés par l'Assemblée générale (A/RES/68/261) le **29 janvier 2014**. Dix principes : pertinence, impartialité et égalité d'accès ; normes professionnelles ; responsabilité et transparence ; prévention des mauvais usages ; sources ; confidentialité ; législation ; coordination nationale ; normes internationales ; coopération internationale **[confirmé]** — https://unstats.un.org/fpos/
- **Code de bonnes pratiques de la statistique européenne** (révision **2017**), 16 principes. Environnement institutionnel : indépendance, coordination (1bis), mandat, ressources, engagement qualité, confidentialité, impartialité. Processus : méthodologie, procédures, charge non excessive, coût-efficacité. Produits : pertinence, exactitude et fiabilité, actualité et ponctualité, cohérence et comparabilité, accessibilité et clarté **[confirmé]** — https://ec.europa.eu/eurostat/web/quality/european-quality-standards/european-statistics-code-of-practice
- **Manuel ONU des cadres nationaux d'assurance qualité (NQAF)**, adopté par la Commission de statistique en **mars 2019** (décision 50/106). Il remplace le modèle de 2012 **[confirmé]** — https://unstats.un.org/unsd/methodology/dataquality/
- **Révisions** : Eurostat a adopté en 2023 une politique générale selon laquelle la révision est un processus normal. Elle distingue révisions **courantes**, **majeures** (planifiées et **annoncées à l'avance**) et **non programmées** **[secondaire, extraits]** — https://ec.europa.eu/eurostat/web/main/data-revision-policy ; https://ec.europa.eu/eurostat/web/products-manuals-and-guidelines/-/ks-ra-13-016
- **Calendrier de diffusion (RDC)** : la RDC a lancé sa **National Summary Data Page (e-GDDS du FMI)** en juin 2025. Elle est portée par le ministère des Finances, avec la BCC et l'INS, et couvre comptes nationaux, prix, finances publiques, dette, monnaie et secteur extérieur. Le calendrier anticipé de diffusion n'est pas mentionné dans le communiqué **[confirmé]** — https://www.imf.org/en/news/articles/2025/06/06/pr-25185-democratic-republic-of-congo-dem-repub-of-congo-implements-the-e-gdds. C'est une source de calendrier à suivre.

#### 2.2.2 Provenance — W3C PROV-O

- **PROV-O** est une Recommandation du W3C du **30 avril 2013**. Classes de base : `Entity`, `Activity`, `Agent`. Propriétés : `wasGeneratedBy`, `used`, `wasDerivedFrom`, `wasAttributedTo`, `wasAssociatedWith`, `startedAtTime`. Termes étendus : `generatedAtTime`, `wasRevisionOf`, `hadPrimarySource` **[confirmé]** — https://www.w3.org/TR/prov-o/
- **DCAT 3** (Recommandation du **22 août 2024**) apporte le versionnage (`dcat:version`, `dcat:previousVersion`, `dcat:hasCurrentVersion`, `dcat:hasVersion`), les séries (`dcat:DatasetSeries`) et la licence au niveau de la distribution (`dcterms:license`) **[confirmé partiellement, page tronquée]** — https://www.w3.org/TR/vocab-dcat-3/
- **Data Package v2** (26 juin 2024) : conteneur Data Package, Data Resource, Table Dialect, Table Schema (types, contraintes, valeurs manquantes, clés étrangères) **[confirmé]** — https://datapackage.org/

#### 2.2.3 Millésimes (vintages) et révisions

- Le modèle **FRED/ALFRED** attribue une **période de temps réel** (`realtime_start`, `realtime_end`) à chaque observation, pour savoir « ce qui était connu à une date donnée » **[confirmé]** — https://fred.stlouisfed.org/docs/api/fred/realtime_period.html
- Pour rdcdata **[déduit]** : on stocke chaque observation avec `period` (temps de validité) et `[recorded_from, recorded_to)` (temps de transaction). Une révision ne réécrit **jamais** une valeur ; elle ferme l'ancienne ligne et en ouvre une nouvelle. La vue « courante » filtre `recorded_to IS NULL`.

#### 2.2.4 Drapeaux de statut d'observation — SDMX CL_OBS_STATUS v2.3

La **version 2.3** a été adoptée le **5/11/2025** ; elle ajoute `_U`, `X` et `R` **[confirmé, document officiel lu]** — https://sdmx.org/?page_id=3215 ; https://sdmx.org/wp-content/uploads/CL_OBS_STATUS_v2_3-for-publication.docx

| Code | Nom | Usage proposé pour rdcdata |
|---|---|---|
| A | Normal value | valeur par défaut |
| B | Time series break | changement de méthode ou de découpage (ex. 11 → 26 provinces en 2015) |
| D | Definition differs | écart mineur de définition |
| E | Estimated value | estimation **par l'émetteur** (ex. INS) |
| F | Forecast value | projections (ex. projections démographiques) |
| G | Experimental value | séries expérimentales |
| I | Value imputed by a receiving agency | **imputation faite par rdcdata** ou par un agrégateur international |
| K / W | Inclus dans une autre catégorie / inclut une autre catégorie | provinces regroupées |
| O | Missing value | manquant, raison non précisée |
| M | Missing; data cannot exist | non applicable |
| L | Missing; exist but not collected | |
| Q | Missing; suppressed | **petites cellules masquées** (confidentialité) |
| P | Provisional value | provisoire |
| S | Strike and other special events | conflit ou crise empêchant la collecte |
| J | Derogation | |
| N | Not significant | faux zéro |
| U | Low reliability | faible fiabilité |
| V | Unvalidated value | brut extrait d'un PDF, **non encore revu** |
| _U | Unknown | statut inconnu |
| X | Status unavailable from external organisation | source externe sans drapeaux (Banque mondiale, HDX) |
| R | Excludes one or more subcategories | sous-couverture |

La liste **CL_CONF_STATUS** existe aussi (v1.4, 30/06/2025) pour la confidentialité **[confirmé, version seulement]**. Les codes sont hétérogènes et **une observation peut porter plusieurs drapeaux** **[confirmé]** — https://sdmx.org/?page_id=4345

#### 2.2.5 Validation de données — quel outil pour un ETL Python léger ?

| Outil | Licence / version | Points forts | Limites pour rdcdata |
|---|---|---|---|
| **pandera** | MIT ; 0.37.0 | Schémas déclaratifs (`DataFrameModel`), *checks*, **validation paresseuse** qui rassemble toutes les erreurs ; backends pandas, **polars**, PyArrow, Ibis, GeoPandas (via pandas) ; extras à la carte | Valide des DataFrames, pas des paquets publiés **[confirmé]** — https://pandera.readthedocs.io/en/stable/ |
| **Frictionless Framework** | MIT ; 5.21.0 (15/10/2026) | `frictionless validate` en ligne de commande et en Python ; erreurs de structure (cellules manquantes, en-têtes en double) et de schéma (types) ; rapports JSON ; valide **Data Package / Table Schema** avec hash et taille | Moins pratique pour des règles métier complexes **[confirmé]** — https://framework.frictionlessdata.io/docs/guides/validating-data.html ; https://pypi.org/project/frictionless/ |
| **Great Expectations (GX Core)** | Apache-2.0 ; 1.25.0 (12/11/2026) ; Python 3.10 à 3.14 | Data Context, Data Sources, Expectation Suites, Validation Definitions, Checkpoints, Actions, **Data Docs** | Beaucoup de concepts et 31 extras optionnels : **trop lourd** pour un ETL en conteneur au MVP **[confirmé pour les concepts ; jugement de poids déduit]** — https://docs.greatexpectations.io/docs/core/introduction/gx_overview ; https://pypi.org/project/great-expectations/ |

**Choix** : pandera dans l'ETL (règles métier) **et** Frictionless sur les sorties publiées (contrat public). pandera propose d'ailleurs un extra Frictionless **[confirmé]**.

#### 2.2.6 Extraction de PDF avec revue humaine

| Outil | Licence | Usage |
|---|---|---|
| **pdfplumber** | MIT | PDF **texte** uniquement, pas d'OCR. Position de chaque caractère et mot (`x0, x1, top, bottom`) ; stratégies de tableau `lines`, `lines_strict`, `text`, `explicit` ; **`debug_tablefinder()`** et `to_image()` pour visualiser **[confirmé]** — https://github.com/jsvine/pdfplumber |
| **Camelot** | Licence **non lue** (section présente) | v2.3.0 ; modes Lattice, Stream, Network, Hybrid et ML (Table Transformer) ; **rapport de parsing** (exactitude, espaces, page) pour filtrer ; PDF texte uniquement ; export CSV, JSON, Excel, HTML, Markdown, SQLite **[confirmé]** — https://camelot-py.readthedocs.io/en/latest/ |
| **Docling** | MIT ; LF AI & Data (IBM Research) | Mise en page, ordre de lecture, **structure de tableaux**, **OCR pour les scans**, exécution locale. `DoclingDocument` contient `ProvenanceItem(page_no, bbox, charspan)` et `TableCell(bbox, row_span, col_span, start/end_row_offset_idx, start/end_col_offset_idx, column_header, row_header, text)` **[confirmé]** — https://docling-project.github.io/docling/ ; https://docling-project.github.io/docling/reference/docling_document/ |

Ces champs permettent une **traçabilité au niveau de la cellule** (page, cadre, ligne et colonne). C'est le socle de la revue humaine (voir la recommandation R12).

### 2.3 UX et produit des portails statistiques modernes

- **Our World in Data** :
  - plus de 14 000 graphiques et plus de 120 thèmes ;
  - page indicateur : graphique, « What you should know about this data », « Data details » (unité, plage de dates, **dernière mise à jour**, **prochaine mise à jour prévue**), FAQ, sources avec dates de récupération, « How to cite », « Reuse » ;
  - téléchargement ZIP (CSV, métadonnées JSON, README), complet ou filtré ;
  - **API de données** (URL CSV et JSON) avec exemples Python, R, Stata et Excel **[confirmé]** — https://ourworldindata.org/grapher/life-expectancy ; https://ourworldindata.org/about
  - **Code** : le dépôt `owid-grapher` (TypeScript, React, MobX, MySQL) « **is no longer available under the MIT licence** ». Toute réutilisation exige une autorisation écrite **[confirmé]**. Le dépôt contient `wrangler.jsonc` et des migrations D1, donc OWID utilise aussi Cloudflare **[déduit]** — https://github.com/owid/owid-grapher
- **ONS, Explore Local Statistics** : recherche par code postal ou nom de zone ; **123 indicateurs locaux** ; téléchargements **XLSX, CSV, CSVW, JSON-stat** ; rapport méthodologique QMI ; liens vers les producteurs des nations dévolues **[confirmé]** — https://www.ons.gov.uk/explore-local-statistics/
- **INSEE, « Dossier complet »** : choix d'une zone par niveau géographique ; recherche par nom ou par code, ou « zone contenant la commune… » **[confirmé]** — https://www.insee.fr/fr/statistiques/zones/2011101
- **IBGE (Cidades@, SIDRA)** : **inaccessibles (HTTP 403)** pendant la mission. Le modèle SIDRA (tableau → variables → classifications et catégories → niveaux territoriaux → périodes) est connu par ailleurs, mais **non revérifié ici** **[déduit]**. Il devrait être documenté par la mission consacrée à l'IBGE.
- **USAFacts** : données **exclusivement gouvernementales** ; dit explicitement quand un sujet n'est pas mesuré ; met les chiffres en contexte de tendance ; non partisan **[confirmé]** — https://usafacts.org/about-usafacts/
- **Gapminder** : CC BY 4.0 avec une mention de crédit imposée **[confirmé]**.
- **SEO, schema.org `Dataset` (Google)** :
  - propriétés **requises** : `name` et `description` (50 à 5000 caractères) ;
  - propriétés recommandées : `license` (URL **versionnée**), `creator` (avec `sameAs` ROR ou ORCID), `distribution` (DataDownload avec `contentUrl` et `encodingFormat`), `spatialCoverage`, `temporalCoverage` (ISO 8601), `variableMeasured`, `identifier`, `isAccessibleForFree`, `version`, `includedInDataCatalog` ;
  - provenance : `isBasedOn` pour des données **significativement modifiées ou agrégées**, `sameAs` pour une simple republication ;
  - DCAT accepté ; plan du site et Rich Results Test recommandés **[confirmé]** — https://developers.google.com/search/docs/appearance/structured-data/dataset

### 2.4 Contexte RDC : connectivité, coût, accessibilité, langues

| Mesure | Valeur | Source et statut |
|---|---|---|
| Individus utilisant Internet, 2024 | **19,7 %** | UIT, repris par la Banque mondiale (IT.NET.USER.ZS). Pages **inaccessibles (403)**, valeur vue dans un extrait de recherche **[secondaire]** — https://datahub.itu.int/data?i=11624 ; https://data.worldbank.org/indicator/IT.NET.USER.ZS |
| Internautes, début 2025 | **34,0 M (30,6 %)** ; autre méthode (Kepios) | **[confirmé]** — https://datareportal.com/reports/digital-2025-democratic-republic-of-the-congo |
| Connexions mobiles, janv. 2025 | 60,3 M (54,3 % de la population) ; **75,1 %** en « haut débit » 3G à 5G (GSMA Intelligence) | **[confirmé via DataReportal]** |
| Usage de l'internet mobile, 2024 | **17 %** de la population ; couverture **3G 68 %, 4G 57 %** (contre 95 % en moyenne africaine) | Rapport GSMA *Driving Digital Transformation in the DRC*. Page GSMA **inaccessible (403)** **[secondaire]** — https://techafricanews.com/2025/09/19/gsma-highlights-strategies-to-expand-connectivity-and-reduce-digital-gaps-in-drc/ |
| Afrique (UIT), 2024 | 38 % d'internautes ; 4G 70 % ; usage urbain 57 % contre rural 23 % ; prix médian du forfait mobile d'entrée de gamme (2 Go) **4,2 % du RNB/hab.** (données seules : 3,9 %), pour une cible de 2 % ; la RDC est au-dessus de la cible dans le graphique, sans valeur lisible | **[confirmé, PDF lu]** — https://www.itu.int/dms_pub/itu-d/opb/ind/D-IND-SDDT_AFR-2025-PDF-E.pdf |
| Coût de 1 Go en RDC | plus d'**un tiers du revenu mensuel moyen** (2018) ; plus de 20 % (2019). **Aucune donnée 2024-2025 trouvée** | A4AI **[secondaire, ancien]** — https://a4ai.org/?p=9988 |
| Part des smartphones | **Non trouvée** pour la RDC. En Afrique subsaharienne, près des deux tiers des abonnés à l'internet mobile utilisent des smartphones 3G ou des téléphones basiques | **[secondaire]** — https://www.gsma.com/newsroom/press-release/new-gsma-report-shows-mobile-internet-connectivity-continues-to-grow-globally-but-barriers-for-3-45-billion-unconnected-people-remain/ |

- **Core Web Vitals** (« bon » au 75e centile) : **LCP ≤ 2,5 s, INP ≤ 200 ms, CLS ≤ 0,1** **[confirmé]** — https://web.dev/articles/vitals
- **PWA hors ligne** : *service worker* + Cache API ; stratégies *cache first* et *network first* ; le navigateur peut arrêter le service worker ; Background Sync est réservé aux tâches courtes **[confirmé]** — https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Offline_and_background_operation
- **WCAG 2.2** : nouveaux critères 2.4.11 *Focus Not Obscured (Minimum)* AA, 2.5.7 *Dragging Movements* AA, **2.5.8 *Target Size (Minimum)* AA**, 3.2.6 *Consistent Help* A, 3.3.7 *Redundant Entry* A, 3.3.8 *Accessible Authentication (Minimum)* AA (plus 3 critères AAA). **4.1.1 Parsing supprimé**. La page lue porte la date du **12 décembre 2024** **[confirmé]** — https://www.w3.org/TR/WCAG22/
- **Langues** : test local sous Node v24.13.0 **[mesuré]**. `Intl` reconnaît **`fr-CD`, `ln-CD`, `sw-CD`**, avec un format numérique et des noms de pays localisés : « 28 sánzá ya zómi na míbalé 2026 » (ln), « 28 Desemba 2026 » (sw), « Republíki ya Kongó Demokratíki » (ln). Le séparateur de milliers diffère selon la langue : espace en fr-CD, point en ln-CD et sw-CD. **Non vérifié dans le runtime Workers (workerd)**.

### 2.5 Choix front (analyse uniquement)

#### 2.5.1 Frameworks SSR sur Cloudflare Workers

La liste officielle Cloudflare comprend React + Vite, **Astro**, React Router, Next.js (via **vinext**, ou l'adaptateur OpenNext), Vue, RedwoodSDK, TanStack Start, **SvelteKit**, Vike, Nuxt, Qwik, Solid, Hono, etc. **[confirmé]** — https://developers.cloudflare.com/workers/framework-guides/web-apps/

| Framework | Ce que dit la doc officielle | Évaluation pour rdcdata |
|---|---|---|
| **Astro** (MIT, npm 7.5.4) | Sortie statique sans adaptateur, ou `@astrojs/cloudflare` pour le rendu à la demande. **Prérendu par page** (`export const prerender = true`). Bindings via `import { env } from "cloudflare:workers"` (Astro 6 et plus ; `Astro.locals.runtime.env` supprimé). Node ≥ 22.12 **[confirmé]** — https://developers.cloudflare.com/workers/framework-guides/web-apps/astro/. **Îlots** : zéro JS par défaut, directives `client:load`, `client:idle`, `client:visible`, `server:defer`, composants Svelte, Preact, React ou Vue au choix **[confirmé]** — https://docs.astro.build/en/concepts/islands/. **i18n** intégrée (`locales`, `fallback`, `getRelativeLocaleUrl`) **[confirmé]** — https://docs.astro.build/en/guides/internationalization/. **Cloudflare a racheté l'équipe Astro le 16/01/2026** ; le framework reste open source **[confirmé via communiqué]** — https://www.cloudflare.com/press/press-releases/2026/cloudflare-acquires-astro-to-accelerate-the-future-of-high-performance-web-development/ | **Recommandé** : site de contenu à 90 %, avec quelques îlots interactifs. Correspond au budget bas débit. |
| **SvelteKit** (MIT, npm 3.7.0) | `@sveltejs/adapter-cloudflare` ; `wrangler.jsonc` généré ; bindings disponibles en local et en production **[confirmé]** — https://developers.cloudflare.com/workers/framework-guides/web-apps/sveltekit/ | Bonne alternative : runtime léger, mais il hydrate toute l'application par défaut **[déduit]**. Moins adapté à un site majoritairement statique. |
| **React Router v8** | SSR par défaut ; plugin Vite Cloudflare (runtime Workers en développement) ; bindings via `context.cloudflare.env` ; prérendu (v7 ≥ 7.13.1 avec drapeau) ; « SPA mode is not currently supported » avec le plugin **[confirmé]** — https://developers.cloudflare.com/workers/framework-guides/web-apps/react-router/ | Runtime React plus lourd côté client **[déduit]**. Utile seulement si l'outil devient une application riche. |
| **Next.js** | Cloudflare recommande **vinext (bêta)** ; OpenNext pour les applications existantes ; ISR en *stale-while-revalidate* **[confirmé]** — https://developers.cloudflare.com/workers/framework-guides/web-apps/nextjs/ | **Écarté** : outillage en bêta, JS client lourd, risque de compatibilité. |

**Limites Workers** : script de 64 Mio non compressé ; CPU **10 ms par requête en offre gratuite**, 30 s par défaut en offre payante ; 128 Mo de mémoire ; **20 000 fichiers statiques en gratuit, 100 000 en payant** ; 25 Mio par fichier ; 100 000 requêtes par jour en gratuit **[confirmé]** — https://developers.cloudflare.com/workers/platform/limits/. Conséquence : ne **pas** prérendre une page statique par combinaison indicateur × territoire (risque de dépasser le quota de fichiers). On prérend les pages éditoriales et on rend à la demande, avec cache, les pages indicateur et territoire **[déduit]**.

#### 2.5.2 Bibliothèques de graphiques et de cartes (poids mesurés, gzip -9, fichiers jsDelivr)

| Bibliothèque | Licence (npm) | Version | Poids gzip **[mesuré]** | Accessibilité |
|---|---|---|---|---|
| Observable Plot | ISC | 0.6.19 | `plot.umd.min.js` 69 Ko + **d3** 7.9.2 complet 92 Ko. Dépend de d3, isoformat et interval-tree-1d ; une construction ESM n'embarque que les modules d3 utilisés **[déduit]** | Sortie **SVG**. Page de doc d'accessibilité **non lue (HTTP 429)** |
| Apache ECharts | Apache-2.0 | 6.1.0 | complet 368 Ko ; `echarts.simple` 169 Ko | Module `aria` : description générée automatiquement, **motifs (decal)** pour les daltoniens. **Désactivé par défaut** ; `AriaComponent` à importer **[confirmé]** — https://echarts.apache.org/handbook/en/best-practices/aria/ |
| Vega-Lite (+ Vega + vega-embed) | BSD-3-Clause | 6.5.0 / 6.4.6 / 8.0.2 | 82 + 186 + 25 ≈ **293 Ko** | Non vérifié (page lue sans info) |
| MapLibre GL JS | BSD-3-Clause | 6.23.1 | `maplibre-gl.mjs` 270 Ko + *worker* 144 Ko + CSS 10 Ko ≈ **424 Ko** | Rendu WebGL ; rien sur l'accessibilité dans le README |
| PMTiles | BSD-3-Clause (projet BSD/ODbL) | 4.5.0 | **8 Ko** | — |

- **PMTiles sur Cloudflare** : archive unique sur **R2**, servie par un Worker en tuiles ZXY et TileJSON. Le cache **ne fonctionne pas sur workers.dev**, il faut un domaine personnalisé. La latence de R2 peut dépasser 500 ms (d'où le cache) ; R2 n'a pas de frais de sortie **[confirmé]** — https://docs.protomaps.com/deploy/cloudflare ; https://docs.protomaps.com/pmtiles/

---

## 3. Recommandations pour rdcdata.org

### (a) Politique de licences et d'attribution

**R1. Trois couches de licence, déclarées dans le README et sur `/fr/licences`.**
- **Code** : Apache-2.0 (déjà en place).
- **Contenus éditoriaux, graphiques et méthodes produits par rdcdata** : **CC BY 4.0**.
- **Données** : **licence par jeu de données**, héritée de la source. Les données *produites* par rdcdata (tables de correspondance de P-codes, harmonisations, agrégats calculés) sont en **CC BY 4.0**, sauf si une source ODbL y entre ; la base dérivée est alors en **ODbL**.

*Justification* : CC BY §3(a) et §2(a)(5)(B) ; ODbL §4.4 et §4.6.

**R2. Classer chaque source dans une des cinq classes** (champ `license_class`). Ce champ conditionne automatiquement l'ETL et les téléchargements.

| Classe | Exemples | Ingestion | Affichage | Téléchargement en masse | API |
|---|---|---|---|---|---|
| `open` | CC BY 4.0, CC BY 3.0 IGO, ODC-BY, CC0, PDDL, Banque mondiale CC BY | oui | oui | oui (CC BY 4.0) | oui |
| `share_alike` | ODbL, CC BY-SA | oui | oui (mention) | **fichier séparé sous ODbL** | oui, avec licence ODbL dans la réponse |
| `non_commercial` | CC BY-NC, conditions OMS | oui | oui, avec badge « réutilisation commerciale interdite » | **exclu du paquet ouvert** ; fichier séparé avec ses conditions | oui, avec avertissement |
| `contractual` | ACLED (EULA), DHS, microdonnées sous *Microdata Research License* | **agrégats seulement, après accord écrit** ; microdonnées jamais | agrégats transformatifs | **non** | **non** |
| `unknown` | PDF de l'INS sans licence, rapports ministériels | oui (en interne) | oui, avec mention « droits réservés à la source » | **non**, jusqu'à une convention | non |

*Justification* : EULA ACLED (§3, §11) ; conditions DHS (extraits) ; conditions OMS ; décret INS 09/45 art. 4 pt 5 (aucune licence) ; Code du numérique art. 169 (obligation de publier, pas de licence).

**R3. Identifiants SPDX** dans `license_id` (`CC-BY-4.0`, `CC-BY-3.0-IGO`, `ODbL-1.0`, `CC-BY-NC-4.0`, `CC0-1.0`, `PDDL-1.0`) et `LicenseRef-…` pour les conditions propres (`LicenseRef-ACLED-EULA-2025`, `LicenseRef-WHO-Data`, `LicenseRef-INS-RDC-non-specifiee`). Toujours stocker l'**URL versionnée** de la licence : Google la demande pour `Dataset.license`. *Présence exacte de `CC-BY-3.0-IGO` dans la liste SPDX : à vérifier.*

**R4. Format d'attribution** (TASL + modifications), affiché à **quatre** endroits :
1. **sous chaque graphique ou carte**, et incrusté dans les exports PNG/SVG : « Source : {Organisation}, *{Titre}* ({année}), {licence}. Traitement : rdcdata.org ({modifications}). Consulté le {date}. » ;
2. sur la **page indicateur** : bloc « Sources et traitement » plus « Comment citer » (texte, BibTeX, RIS) ;
3. dans chaque **ZIP de téléchargement** : `datapackage.json` (licences, sources, contributeurs) + `README.md` + `CITATION.cff` ;
4. sur la page **`/fr/sources`** : registre de toutes les sources avec licence et date.

Cas particuliers : **ACLED** (date d'accès + filtres, pas de logo) ; **Gapminder** (mention imposée) ; **OMS** (pays fournisseurs + date d'accès) ; fonds de carte **OpenStreetMap** (« © contributeurs OpenStreetMap », ODbL ; *mention exacte à vérifier dans la mission cartographie*).

**R5. Ne jamais ajouter de restriction** sur la réutilisation dans les conditions d'utilisation de rdcdata. La clause dit : « chaque jeu conserve la licence de sa source ; rdcdata n'ajoute aucune restriction ». *Justification* : CC BY §2(a)(5)(B).

**R6. Mentions légales et confidentialité** (pages `/fr/mentions-legales` et `/fr/confidentialite`, traduites en 4 langues) :
- éditeur (personne ou association), directeur de publication, contact, hébergeur (Cloudflare, Inc.) ;
- licence ;
- **avertissement « rdcdata n'est pas une autorité statistique ; les statistiques officielles de la RDC sont produites par l'INS et les autorités statistiques au sens de l'ordonnance-loi n° 26/015 »** ;
- politique de correction des erreurs ;
- données personnelles : aucune collecte au MVP, aucun cookie, Cloudflare Web Analytics.

*Justification* : ordonnance-loi 26/015 (INS « Autorité statistique principale », visa statistique) ; Code du numérique art. 186 et 201.

**R7. Démarches à engager tôt** :
1. **convention de réutilisation avec l'INS** : licence ouverte explicite, à défaut une autorisation écrite ; s'appuyer sur l'art. 169 du Code du numérique et sur le principe ONU n° 1 (égalité d'accès) ;
2. **demande écrite à ACLED** avant toute utilisation ;
3. **avis d'un juriste congolais** sur les points suivants : art. 13, 15 et 17 du Code du numérique (régime déclaratif éventuel) ; dispositions de diffusion de l'ordonnance-loi 26/015 ; art. 28 de l'ordonnance-loi 86-033 (statut des chiffres bruts).

### (b) Politique qualité, révisions et provenance (champs à stocker)

**R8. Charte qualité rdcdata (8 engagements)**, publiée sur `/fr/methodes/charte`. C'est une version courte des Principes de l'ONU et du Code de bonnes pratiques européen :
1. impartialité et égalité d'accès (mêmes données pour tous, au même moment) ;
2. transparence des sources et des méthodes (chaque chiffre est relié à sa source) ;
3. exactitude et revue (aucune valeur extraite d'un PDF n'est publiée sans revue humaine) ;
4. révisions annoncées et tracées (aucune valeur n'est écrasée) ;
5. calendrier de diffusion publié ;
6. confidentialité (masquage des petites cellules, drapeau `Q`) ;
7. cohérence et comparabilité (P-codes, nomenclatures, ruptures signalées par `B`) ;
8. accessibilité et clarté (4 langues, WCAG 2.2 AA, téléchargements ouverts).

**R9. Modèle de provenance (PROV-O) : champs à ajouter au schéma** (évolution de `migrations/0001_init.sql`) :

```text
source_files            -- Entity : un fichier brut immuable dans R2
  id (sha256)           PK : l'empreinte EST l'identifiant
  dataset_id            -> datasets
  r2_key                ex. raw/{source}/{sha256}.{ext}
  url_retrieved         URL exacte téléchargée
  retrieved_at          UTC ISO 8601 (prov:generatedAtTime côté rdcdata)
  http_etag, http_last_modified, bytes, media_type
  source_published_at   date de publication déclarée par la source
  source_version        version déclarée (ex. « COD-AB 2026 »)

etl_runs                -- Activity
  id (uuid), pipeline, started_at, ended_at, status
  git_commit            commit du dépôt (reproductibilité)
  container_image       empreinte (digest) de l'image du conteneur ETL
  lockfile_sha256       empreinte de etl/uv.lock
  params_json           paramètres d'exécution
  triggered_by          cron | manuel:{agent}

etl_run_inputs (run_id, source_file_id)     -- prov:used
releases                -- millésime publié par rdcdata (prov:Entity, dcat:version)
  id ('2027-01-15'), run_id, published_at, notes_fr, notes_en, is_major

agents                  -- Agent : organisations, logiciel, réviseurs humains
  id, kind (org|software|person), name, url, ror_id

observations (version bitemporelle)
  indicator_id, pcode, period              -- clé métier
  recorded_from (release_id), recorded_to (release_id NULL = courant)
  value, unit_mult, decimals
  obs_status            CSV de codes CL_OBS_STATUS v2.3 (ex. 'P,E')
  conf_status           CL_CONF_STATUS (F = libre, C = confidentiel…)
  nature                officiel | estimation_internationale | modélisé | calculé_rdcdata | référence_historique
  source_file_id        -> source_files (prov:wasDerivedFrom)
  run_id                -> etl_runs (prov:wasGeneratedBy)
  extraction_id         -> pdf_extractions (si issue d'un PDF)
  comment_obs           note libre (SDMX COMMENT_OBS)
  PRIMARY KEY (indicator_id, pcode, period, recorded_from)

datasets (champs à ajouter) : license_class, license_spdx, license_url_versioned,
  attribution_template, access_date_required (bool), commercial_reuse (bool),
  redistribution (full|aggregate_only|none), next_release_expected, release_calendar_url
```

**R10. Révisions** :
- chaque publication crée une **release** (millésime) ;
- une valeur révisée ferme l'ancienne ligne (`recorded_to`) et en ouvre une nouvelle ;
- l'API accepte `?vintage=YYYY-MM-DD` (logique ALFRED) ;
- la page indicateur affiche « Révisé le … (ancienne valeur : …) » ;
- les **révisions majeures** (nouvelle base de population, découpage provincial) sont annoncées dans le calendrier, conformément à la politique Eurostat.

Les millésimes multiplient le volume : il faut surveiller les **10 Go par base D1** et, au besoin, archiver les anciens millésimes en Parquet sur R2.

**R11. Calendrier de diffusion** :
- page `/fr/calendrier` et fichier `calendrier.ics` (prochaines mises à jour rdcdata) ;
- pour chaque source, champ `next_release_expected` (comme OWID) ;
- suivre la NSDP e-GDDS de la RDC (FMI) pour les séries macroéconomiques.

**R12. Flux PDF avec revue humaine** :
1. **Triage** : pdfplumber compte les caractères par page. Sans texte, la page est un scan et passe par Docling (OCR).
2. **Extraction** : Camelot (lattice ou stream, avec score d'exactitude) **et/ou** pdfplumber (stratégie `lines` ou `text`) pour les PDF texte ; Docling pour les scans et les mises en page complexes.
3. **Normalisation** : noms de provinces → P-codes ; unités ; nombres au format français.
4. **Contrôles automatiques (pandera)** : somme des provinces = total national (tolérance) ; bornes plausibles ; cohérence avec l'année précédente.
5. **Revue humaine** : interface qui montre la **découpe d'image de la page** (`to_image`, `bbox`) à côté de la valeur extraite ; deux états, `V` (non validé) puis `A`, `E` ou `P` après revue ; double saisie pour les tableaux critiques.
6. **Publication**, avec traçabilité par cellule :

```text
pdf_extractions
  id, source_file_id (sha256 du PDF), page_no, table_index,
  row_idx, col_idx, bbox (x0,y0,x1,y1), raw_text,
  tool ('camelot'|'pdfplumber'|'docling'), tool_version, tool_params_json, tool_score,
  crop_r2_key (image de la cellule ou du tableau),
  reviewed_by (agent), reviewed_at, review_status (pending|approved|corrected|rejected),
  corrected_value, review_note
```

**R13. Validation** :
- **pandera** (backend polars ou pandas) dans chaque étape de transformation, en mode `lazy=True` pour un rapport complet ;
- **Frictionless** (`frictionless validate datapackage.json`) en CI sur chaque paquet publié ;
- Great Expectations reporté (à reconsidérer si plusieurs équipes et des Data Docs deviennent utiles).

**R14. Reproductibilité** :
- fichiers bruts immuables, nommés par sha256 dans R2 ;
- `uv.lock` versionné ;
- image de conteneur ETL identifiée par son empreinte (digest) ;
- manifeste d'exécution JSON écrit dans R2 (`runs/{run_id}/manifest.json`) ;
- cible `make rebuild RELEASE=…` capable de reconstruire les bases D1 depuis R2 et le code au commit donné.

### (c) Principes produit et UX, et budget de performance

**R15. Types de pages et URL stables** (préfixe de langue `fr|ln|sw|en`) :
- `/{lang}/indicateurs/{slug}` : graphique, carte et tableau en onglets ; « À savoir » ; détails (unité, couverture, dernière et prochaine mise à jour) ; sources ; citer ; télécharger ; révisions ;
- `/{lang}/territoires/{pcode}-{slug}` : « fiche province », équivalent de Cidades@ et du dossier complet INSEE ; résumé, puis chiffres clés par thème, comparaison avec le pays et les provinces voisines, téléchargement ;
- `/{lang}/comparer?ind=…&zones=…` : comparateur ;
- `/{lang}/cartes/{slug}` : carte ;
- `/{lang}/agregats/{id}` : tableau multidimensionnel façon **SIDRA**, pour les futurs agrégats ;
- `/{lang}/themes/{theme}`, `/{lang}/sources`, `/{lang}/methodes`, `/{lang}/calendrier`, `/{lang}/api` ;
- `/{lang}/histoire/…` : section **séparée**, avec bandeau « Référence historique » et sans mélange avec les indicateurs actuels.

**R16. Principes produit** :
1. chaque chiffre est cliquable jusqu'à sa source (provenance visible) ;
2. le drapeau de statut est visible (badges « provisoire », « estimé », « imputé par rdcdata ») ;
3. dire quand une donnée n'existe pas, comme USAFacts (« Aucune donnée provinciale depuis … ») ;
4. **tableau de données toujours disponible** comme alternative aux graphiques et cartes ;
5. téléchargement en un clic (CSV + `datapackage.json` + README, complet ou filtré) et URL d'API copiable, comme OWID ;
6. pas de jargon, une explication courte par indicateur, rédigée en français puis traduite ;
7. neutralité : pas de classement des ethnies, pas de chiffres politiques sur les ethnies (règle du contexte).

**R17. SEO** :
- JSON-LD `Dataset` sur chaque page indicateur et agrégat : `name` ; `description` (≥ 50 caractères) ; `license` (URL versionnée) ; `creator` ; `isBasedOn` (source) ; `distribution` (DataDownload CSV et JSON) ; `spatialCoverage` (RDC ou province) ; `temporalCoverage` ; `variableMeasured` ; `version` (release) ; `includedInDataCatalog` (rdcdata.org) ; `isAccessibleForFree: true` ;
- plan du site par langue, et liens `hreflang` (*à vérifier dans la doc Google i18n*).

**R18. Budget de performance** (choix de rdcdata, justifié par le coût des données et la couverture 4G de 57 % ; seuils à valider sur de vrais appareils) :

| Ressource | Budget (compressé) |
|---|---|
| HTML + CSS + JS critique d'une page sans graphique interactif | **≤ 100 Ko** |
| JS total d'une page indicateur avec graphique interactif | **≤ 120 Ko** (Plot + modules d3 utilisés ; mesure complète actuelle : 69 + 92 Ko, à réduire par *tree-shaking*) |
| Données JSON d'un graphique | ≤ 50 Ko |
| Carte par défaut | **SVG des 26 provinces rendu côté serveur** (géométries simplifiées, objectif ≤ 60 Ko). Pas de WebGL |
| Carte interactive avancée (MapLibre + PMTiles) | ≈ 430 Ko, **chargée seulement à la demande** (bouton « Explorer la carte ») |
| Polices | système, ou une seule police variable en sous-ensemble ≤ 30 Ko |
| Core Web Vitals (p75 mobile) | LCP ≤ 2,5 s ; INP ≤ 200 ms ; CLS ≤ 0,1 |

**R19. Bas débit et hors ligne** :
- PWA : *service worker* en *cache first* pour les ressources versionnées et en *network first* pour les données, avec repli sur le cache et la mention « données du {date} » ;
- « Enregistrer cette fiche pour consultation hors ligne » ;
- fiches province exportables en **PDF léger et CSV**, faciles à partager par messagerie ;
- respect de l'en-tête `Save-Data` (*mécanisme à vérifier*).

**R20. Accessibilité WCAG 2.2 AA** :
- cibles ≥ 24 × 24 px (2.5.8) ; focus jamais masqué (2.4.11) ; pas d'interaction réservée au glisser (2.5.7, pour le curseur temporel) ; aide placée au même endroit sur toutes les pages (3.2.6) ;
- graphiques : SVG avec `<title>` et `<desc>`, description textuelle générée (« La population du Kasaï a augmenté de … entre … et … »), palettes sûres pour les daltoniens, motifs en plus des couleurs.

**R21. Multilinguisme** :
- `Intl` avec `fr-CD`, `ln-CD`, `sw-CD` et `en` ;
- textes d'interface dans des fichiers de messages ; noms d'indicateurs dans `indicators.name_{lang}` ;
- repli vers le français si une traduction manque (`fallback` d'Astro), signalé à l'utilisateur ;
- relecture par des locuteurs natifs avant publication ;
- **décision à prendre** sur le séparateur de milliers : celui de la langue, ou une espace fine partout ;
- vérifier le support ICU des locales `ln` et `sw` dans workerd.

### (d) Pile front recommandée

**R22. Astro + adaptateur `@astrojs/cloudflare` sur Workers** (sortie `server`, pages éditoriales prérendues).
- Les îlots ne chargent du JS que pour les graphiques interactifs, le comparateur et la carte avancée.
- Composants d'îlots en **Svelte** (runtime léger, *déduit*) ou en Preact.
- Les données passent par les bindings D1 et R2 via `cloudflare:workers`.
- Justification :
  - doc Cloudflare (prérendu par page, bindings) ;
  - doc Astro (zéro JS par défaut, i18n intégrée) ;
  - rachat par Cloudflare, qui réduit le risque de compatibilité à long terme ;
  - site majoritairement en lecture, ce qui va avec le budget R18.
- Alternative : SvelteKit. Écartés : Next.js (vinext en bêta, lourd) et React Router (runtime React).

**R23. Graphiques** :
- **Observable Plot** (ISC), en SVG, accessible par nature, grammaire concise ;
- **rendu SVG statique côté serveur ou au build** pour la première vue, puis hydratation en îlot `client:visible` pour l'interactivité. *Rendu de Plot hors navigateur (option `document`) : à vérifier dans la doc Plot, page inaccessible pendant la mission* ;
- **ECharts** en réserve pour des visualisations très interactives (Apache-2.0, aria et motifs intégrés), mais 169 à 368 Ko ;
- **Vega-Lite** non retenu (≈ 293 Ko), bien que ses spécifications JSON soient pratiques à stocker.

**R24. Cartes** :
- par défaut, **SVG choroplèthe côté serveur** (Turf.js / TopoJSON simplifié dans le Worker ou au build) ;
- en mode avancé, **MapLibre GL JS (BSD-3) + PMTiles sur R2**, servi par un Worker sur un **domaine personnalisé** (cache), par exemple `tuiles.rdcdata.org`.

---

## 4. Risques et points d'attention

1. **Texte officiel de l'ordonnance-loi 26/015 introuvable**. Ses règles de diffusion pourraient encadrer la rediffusion de statistiques officielles par des tiers, ou exiger un visa ou une mention. Date de signature incertaine (7 ou 17 septembre 2026).
2. **ACLED** : clause « produit concurrent », interdiction de l'accès direct via un tableau de bord, usage non commercial seulement. Une intégration naïve exposerait le projet à une violation contractuelle.
3. **DHS** : pages de conditions inaccessibles ; microdonnées interdites de redistribution. Aucune ingestion avant lecture complète des conditions.
4. **ODbL contaminant** : si une source ODbL (OSM, certaines données de la Banque mondiale) est fusionnée dans le téléchargement global, **tout le paquet** doit passer sous ODbL.
5. **Droits sur les PDF de l'INS** : statut incertain (art. 28 de l'ordonnance-loi 86-033, source secondaire). Risque de réclamation sans convention.
6. **Code du numérique, Livre I** : un régime de déclaration pourrait viser les services numériques « à destination » de la RDC (art. 3 et 13). L'APD n'est peut-être pas opérationnelle, ce qui rend la déclaration des traitements (art. 186) incertaine.
7. **Confusion avec la statistique officielle** : un portail « national » non officiel peut être perçu comme concurrent de l'INS. D'où l'importance de l'avertissement R6 et d'un partenariat.
8. **Sensibilité ethnique et conflits** : catégories particulières (définition 10, art. 195) ; risque d'usage politique. Rester au patrimoine agrégé et masquer les petites cellules.
9. **Volume D1** : les millésimes multiplient les lignes ; il faut un plan d'archivage vers R2 et Parquet.
10. **Quota de fichiers statiques Workers** (20 000 en gratuit) et **CPU de 10 ms en gratuit** : le rendu SVG côté serveur dans le Worker peut dépasser ce temps. Prérendre au build ou dans l'ETL, ou passer à l'offre payante.
11. **Données de connectivité incertaines** : 19,7 % (UIT) contre 30,6 % (Kepios) ; aucune part de smartphones ni prix de 2024 trouvés pour la RDC. Le budget de performance repose sur des hypothèses prudentes.
12. **Code d'OWID non réutilisable** (licence retirée) : tout composant inspiré d'OWID doit être réécrit.
13. **Qualité des traductions** en lingala et swahili : il faut des relecteurs humains, sinon le risque de contresens sur des notions statistiques est réel.

## 5. Questions ouvertes

1. Obtenir le **texte du Journal officiel** de l'ordonnance-loi n° 26/015 et de sa loi de ratification. Quelles règles de diffusion, de réutilisation et de visa s'appliquent à un diffuseur tiers ?
2. L'INS accepte-t-il une **convention** de réutilisation, voire une licence ouverte, pour ses publications ? Quel interlocuteur ?
3. rdcdata relève-t-il d'un régime de déclaration au titre des art. 13, 15 et 17 du Code du numérique ? L'APD est-elle installée ?
4. **ACLED** : confirmer par écrit ce qui est permis pour un portail public non commercial (agrégats province × mois ?).
5. **DHS** : lire les conditions complètes depuis un accès non bloqué. Les indicateurs STATcompiler ou API peuvent-ils être republiés ?
6. Licences précises de **COD-AB 2026** et **COD-PS 2020** sur HDX (pages HDX en 403 pendant la mission), à vérifier avec la mission sources.
7. Statut juridique de l'éditeur (association ? personne physique ?) pour les mentions légales.
8. Données récentes sur le **prix de 1 Go** et la **part des smartphones** en RDC (UIT DataHub, GSMA). Faut-il mesurer sur le terrain (tests sur un appareil d'entrée de gamme à Kinshasa et en province) ?
9. Rendu de Plot côté serveur dans workerd (DOM factice) ou au build ? Coût CPU ?
10. Format des nombres en lingala et swahili : suivre CLDR (séparateur point) ou harmoniser ?
11. Faut-il ajouter plus tard **kikongo et tshiluba** (autres langues nationales) ? Point non vérifié ici.
12. Identifiant `CC-BY-3.0-IGO` dans la liste SPDX ; licence exacte de Camelot.
13. Faut-il enregistrer **rdcdata.cd** ? Le registre .cd n'est pas identifié avec certitude.

## 6. Sources (URL réellement consultées)

| URL | Statut |
|---|---|
| https://creativecommons.org/licenses/by/4.0/legalcode | lue |
| https://creativecommons.org/licenses/by/3.0/igo/ | lue |
| https://creativecommons.org/use-remix/attribution/ | lue (mention TASL seulement) |
| https://opendatacommons.org/licenses/odbl/summary/ | lue |
| https://opendatacommons.org/licenses/odbl/1-0/ | lue |
| https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets | lue (renvoie aux conditions des jeux de données) |
| https://datacatalog.worldbank.org/public-licenses | lue |
| https://acleddata.com/terms-of-use/ | lue (page d'index) |
| https://acleddata.com/eula | lue |
| https://acleddata.com/attributionpolicy | lue |
| https://dhsprogram.com/data/terms-of-use.cfm , https://dhsprogram.com/Data/terms-of-use.cfm , https://dhsprogram.com/Data/Terms-of-Use.cfm | **inaccessibles (403)** ; extraits de recherche seulement |
| https://data.humdata.org/faqs/licenses | **inaccessible (403)** |
| https://docs.humdata.org/about/data-licenses | lue |
| https://www.who.int/about/policies/publishing/data-policy/terms-and-conditions | lue |
| https://ourworldindata.org/faqs | lue |
| https://ourworldindata.org/about | lue |
| https://ourworldindata.org/grapher/life-expectancy | lue |
| https://ourworldindata.org/owid-grapher-is-now-open-source | **inaccessible (404)** |
| https://github.com/owid/owid-grapher | lue |
| https://www.gapminder.org/free-material/ | lue |
| https://usafacts.org/about-usafacts/ | lue |
| https://www.ons.gov.uk/explore-local-statistics/ | lue |
| https://www.insee.fr/fr/statistiques/zones/2011101 | lue |
| https://cidades.ibge.gov.br/ | **inaccessible (403)** |
| https://sidra.ibge.gov.br/ | **inaccessible (403)** |
| https://developers.google.com/search/docs/appearance/structured-data/dataset | lue |
| https://decrypt-eco.net/2026/09/13/rdc-tshisekedi-signe-la-reforme-statistique-42-ans-apres-le-dernier-recensement/ | lue |
| https://www.congoquotidien.com/2026/10/22/senat-ratifie-reforme-statistique/ | lue |
| https://www.opinion-info.cd/politique/2026/09/12/rdc-felix-tshisekedi-signe-lordonnance-loi-qui-reorganise-la-production-des | lue |
| https://acp.cd/nation/promulgation-de-la-loi-portant-organisation-de-lactivite-statistique-en-rdc/ | lue |
| https://acp.cd/nation/le-president-tshisekedi-fixe-les-conditions-dorganisation-de-lactivite-statistique-en-rdc/ | lue |
| https://actualite.cd/2026/10/22/rdc-le-senat-ratifie-lunanimite-lordonnance-loi-portant-organisation-de-lactivite | extrait de recherche seulement |
| https://www.paris21.org/sites/default/files/RDC_DECRET_CREATION_INS.PDF | lue (texte extrait du PDF) |
| https://www.leganet.cd/Legislation/Droit%20administratif/Urbanismevoiries/Div/O.78.397.03.10.1978.htm | référencée (non lue) |
| https://droitnumerique.cd/wp-content/uploads/2024/08/Code-du-numerique-I-RD-Congo.pdf | lue (texte extrait ; copie non officielle) |
| https://www.leganet.cd/Doctrine.textes/DroitPenal/Code.numerique.2023.pdf | référencée (non lue) |
| https://www.refworld.org/node/150225 | référencée (non lue) |
| https://lexing.be/en/news/studies-and-white-papers/protection-des-donnees-en-rdc/ | lue |
| https://pacmap.dev/regulation/cd-digital-code-2023 | extrait de recherche seulement |
| https://www.wipo.int/wipolex/en/legislation/details/7511 | référencée (non lue) |
| https://c.enwp.org/wiki/Commons:FOP_DRC | extrait de recherche seulement |
| https://www.gandi.net/fr/domain/tld/cd , https://www.safenames.net/domain-names/domain-name-regulations/cd | extraits de recherche seulement |
| https://unstats.un.org/fpos/ | lue |
| https://ec.europa.eu/eurostat/web/quality/european-quality-standards/european-statistics-code-of-practice | lue |
| https://unstats.un.org/unsd/methodology/dataquality/ | lue |
| https://ec.europa.eu/eurostat/web/main/data-revision-policy , https://ec.europa.eu/eurostat/web/products-manuals-and-guidelines/-/ks-ra-13-016 | extraits de recherche seulement |
| https://www.imf.org/en/news/articles/2025/06/06/pr-25185-democratic-republic-of-congo-dem-repub-of-congo-implements-the-e-gdds | lue |
| https://www.w3.org/TR/prov-o/ | lue (partiellement, 100 000 premiers caractères) |
| https://www.w3.org/TR/vocab-dcat-3/ | lue (partiellement) |
| https://datapackage.org/ | lue |
| https://fred.stlouisfed.org/docs/api/fred/realtime_period.html | lue |
| https://sdmx.org/?page_id=4345 | lue |
| https://sdmx.org/?page_id=3215 | lue |
| https://sdmx.org/wp-content/uploads/CL_OBS_STATUS_v2_3-for-publication.docx | lue (texte extrait) |
| https://search.r-project.org/CRAN/refmans/statcodelists/html/CL_OBS_STATUS.html | lue (sans les codes) |
| https://pandera.readthedocs.io/en/stable/ | lue |
| https://framework.frictionlessdata.io/docs/guides/validating-data.html | lue |
| https://pypi.org/project/frictionless/ | lue |
| https://docs.greatexpectations.io/docs/core/introduction/ | lue (page d'accueil) |
| https://docs.greatexpectations.io/docs/core/introduction/gx_overview | lue |
| https://pypi.org/project/great-expectations/ | lue (partiellement) |
| https://github.com/jsvine/pdfplumber | lue |
| https://camelot-py.readthedocs.io/en/master/ | **inaccessible (404)** |
| https://camelot-py.readthedocs.io/en/latest/ | lue |
| https://docling-project.github.io/docling/ | lue |
| https://docling-project.github.io/docling/concepts/docling_document/ | lue |
| https://docling-project.github.io/docling/reference/docling_document/ | lue (partiellement) |
| https://datareportal.com/reports/digital-2025-democratic-republic-of-the-congo | lue |
| https://datahub.itu.int/data/?e=COD | **inaccessible (403)** |
| https://data.worldbank.org/indicator/IT.NET.USER.ZS?locations=CD | **inaccessible (403)** |
| https://www.itu.int/dms_pub/itu-d/opb/ind/D-IND-SDDT_AFR-2025-PDF-E.pdf | lue (texte extrait) |
| https://www.gsma.com/about-us/regions/africa/gsma_resources/drc-digital-economy-report/ | **inaccessible (403)** |
| https://techafricanews.com/2025/09/19/gsma-highlights-strategies-to-expand-connectivity-and-reduce-digital-gaps-in-drc/ | lue |
| https://www.gsma.com/newsroom/press-release/new-gsma-report-shows-mobile-internet-connectivity-continues-to-grow-globally-but-barriers-for-3-45-billion-unconnected-people-remain/ | extrait de recherche seulement |
| https://a4ai.org/?p=9988 | extrait de recherche seulement |
| https://web.dev/articles/vitals | lue |
| https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Offline_and_background_operation | lue |
| https://www.w3.org/TR/WCAG22/ | lue (partiellement) |
| https://developers.cloudflare.com/workers/framework-guides/web-apps/ | lue |
| https://developers.cloudflare.com/workers/framework-guides/web-apps/astro/ | lue |
| https://developers.cloudflare.com/workers/framework-guides/web-apps/sveltekit/ | lue |
| https://developers.cloudflare.com/workers/framework-guides/web-apps/react-router/ | lue |
| https://developers.cloudflare.com/workers/framework-guides/web-apps/nextjs/ | lue |
| https://developers.cloudflare.com/workers/platform/limits/ | lue |
| https://developers.cloudflare.com/web-analytics/about/ | lue |
| https://www.cloudflare.com/press/press-releases/2026/cloudflare-acquires-astro-to-accelerate-the-future-of-high-performance-web-development/ | extrait de recherche (communiqué officiel) |
| https://docs.astro.build/en/concepts/islands/ | lue |
| https://docs.astro.build/en/guides/internationalization/ | lue |
| https://echarts.apache.org/handbook/en/best-practices/aria/ | lue |
| https://observablehq.com/plot/features/accessibility | **inaccessible (429)** |
| https://github.com/observablehq/plot | lue |
| https://github.com/maplibre/maplibre-gl-js | lue |
| https://vega.github.io/vega-lite/ | lue (aucune info sur la licence) |
| https://docs.protomaps.com/pmtiles/ | lue |
| https://docs.protomaps.com/deploy/cloudflare | lue |
| https://bundlephobia.com/api/size?package=… | **inaccessible (403)** ; remplacé par une mesure directe |
| Registre npm (`npm view` : versions et licences) et fichiers `cdn.jsdelivr.net/npm/...` | **[mesuré]** : poids gzip calculés localement, aucun code exécuté |
