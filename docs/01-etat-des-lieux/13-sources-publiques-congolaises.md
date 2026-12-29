# 13 — Sources publiques congolaises : accès et réutilisation sans entité juridique

> Vérifié le 2026-12-29 : deux agents de recherche (droit, sources), plus des pages lues directement par la session
> principale. Une page par appel, sans robot, sans compte, sans contourner de blocage. Marqueurs :
> **[lu]** texte primaire lu ; **[sec]** source secondaire ; **[nv]** non vérifié ; **[déduit]** conclusion.
> Question posée par le porteur : rdcdata, mené par un particulier sans ASBL (ADR 0023, point 11), peut-il obtenir
> et republier les données de l'INS et des ministères, et quels cas exigent une entité ?

## 1. Réponse courte

Un particulier peut **obtenir** et **republier les chiffres** publiés par l'INS et les ministères, en citant la
source : aucun texte lu n'exige une personne morale pour cela. Trois limites :

1. **Les documents eux-mêmes** (rapports, annuaires, PDF, mise en page) sont protégés par le droit d'auteur : on
   republie les chiffres dans notre format, avec citation et lien, pas les fichiers.
2. **Les conditions explicites d'une source** s'appliquent : la BCC interdit la collecte automatisée et la
   rediffusion par script.
3. **Rien n'est présenté comme « statistique officielle »** ni sous le sceau de l'INS (ordonnance-loi 26/015,
   texte non trouvé).

Les cas qui demandent vraiment une entité ou une convention sont peu nombreux (§5).

## 2. Cadre juridique

| Texte | Ce qu'il dit | Statut |
|---|---|---|
| Ordonnance-loi 86-033 (droit d'auteur), **art. 7** | « Les actes officiels de l'autorité ne font naître aucun droit d'auteur » ; mais les « publications littéraires, artistiques ou scientifiques faites par les pouvoirs publics » sont protégées | [lu], WIPO Lex, texte français (https://www.wipo.int/wipolex/fr/text/492193) |
| 86-033, art. 4 | protège les « œuvres de l'esprit » ; 4(m) les recueils par le choix et la disposition. Aucun article n'exclut expressément les faits ; un chiffre brut n'est pas une œuvre | [lu] ; exclusion des faits [déduit] |
| 86-033, art. 24 | citations et extraits libres « dans un but culturel, scientifique, didactique, de critique », avec la source | [lu] |
| 86-033 | aucun droit *sui generis* sur les bases de données | [lu] |
| Code du numérique (ordonnance-loi 23/010), **art. 169** | « Les administrations sont tenues de publier en ligne et/ou de communiquer les documents administratifs » à qui les demande | [lu] |
| Code du numérique, art. 170 | ce droit vaut pour les « documents finaux » ; exclut notamment les documents « dont les tiers détiennent les droits » | [lu] |
| Code du numérique | aucun article sur la réutilisation, la licence ou les données ouvertes | [lu], recherche « réutilis » sans résultat |
| Code du numérique, art. 13, 15, 17 | régimes d'autorisation (art. 15) et de déclaration (art. 17) à listes fermées ; un portail statistique n'y figure pas, mais un arrêté peut compléter les listes | [lu] |
| Code du numérique, art. 186 et suivants | déclaration préalable pour tout traitement de données personnelles ; des statistiques agrégées n'en sont pas ; restent les journaux techniques | [lu] ; [déduit] |
| Code du numérique, art. 360 | punit qui « initie ou relaie une fausse information contre une personne » : risque réel d'un portail de données, plus que le droit d'auteur | [lu] ; [déduit] |
| **Ordonnance-loi 26/015** (statistique, 2026) | existe : première loi statistique depuis l'indépendance selon l'ACP, 95 articles, secret statistique, « visa statistique » de l'INS. Ratifiée par le Sénat le 21/10/2026. Date : 7/09 (la plupart des sources) ou 17/09/2026 (ACP). **Texte intégral non trouvé** : on ne sait pas si le visa vise la collecte seule ou aussi la diffusion par des tiers | [sec] (https://acp.cd) |
| Décret 09/45 (INS), art. 4 point 5 | mission « de publier et de diffuser, sous réserve de l'intérêt national, les résultats de ses travaux » ; rien sur licence ni tiers | [lu] |
| Constitution de 2006, art. 24 | « Toute personne a droit à l'information » ; pas de loi d'accès à l'information (proposition Djoli en commission, septembre 2026) | [lu] ; [sec] |

Pratique : presse, ONG et chercheurs (Ebuteli, GEC, Congo Check) citent couramment les chiffres de l'INS, de la
CENI et des ministères sans convention connue. Aucun procès connu pour la republication de statistiques ; les
poursuites visent la diffamation ou les « fausses nouvelles » [sec].

**Corrections au rapport 06** :
- l'article utile de 86-033 est l'art. 7, pas l'art. 28 ;
- la « Loi n° 14/011 du 10 juillet 2014 » que le site de l'INS présente comme loi statistique est en réalité la loi
  sur le secteur de l'électricité (17/06/2014) [sec]. Les trois « textes légaux » de cette page n'ont pas de
  fichier (lien `#`) : la liste n'est pas une source juridique fiable.

## 3. Sources, une par une

Échelle : **A** obtenable et republiable (licence ou conditions explicites) ; **B** obtenable, conditions muettes
(chiffres republiables avec citation, §2) ; **C** entité, convention ou autorisation écrite nécessaire ;
**D** indisponible.

| Producteur | Ce qui est publié | Format | Conditions | Verdict |
|---|---|---|---|---|
| **INS, portail `ins.gouv.cd`** (nouveau ; `ins.cd` sans DNS, `ins-rdc.org` en 403) | 15 indicateurs : IPC hebdomadaire et mensuel, comptes nationaux (2005-2023, croissance 2025), **incidence de la pauvreté dans les 26 provinces** (ECVM), IDE, dette, mines et pétrole (2020-2025) | export CSV et Excel dans le navigateur ; données en JSON tirées des Excel source ; pas d'API documentée | « © 2026 Institut National de la Statistique. Tous droits réservés. » ; lien « Conditions d'utilisation » vide | **B** [lu] |
| INS, publications | liste chargée par JavaScript, non lue ; dernier annuaire trouvé : 2020 (PNUD) ; ECVM 2024 en PDF (PNUD), microdonnées absentes | PDF | — | B / [nv] |
| Ministère du Plan (`plan.gouv.cd`) | page statistiques vide ; notes de conjoncture en PDF ; RGPH-2 sans données. Le site renvoie encore vers `ins-rdc.org` et vers le domaine détourné `rgph-rdc.org` | PDF | « Tous droits réservés » | D (données), B (notes) |
| **Budget (`budget.gouv.cd`)** | exécution 2025 mensuelle, dont **charges transférées aux provinces** par province et rubrique (janvier, février, mars, juillet, août) ; 2026 vide | PDF natif (probable) | « © 2024 Ministère du Budget », rien d'autre | **B** [lu] |
| Finances (`finances.gouv.cd`), DGTCP | aucune série publiée | — | « Tous droits réservés » | D |
| **BCC (`bcc.cd`)** | séries monétaires, change, IPC | tableaux exportables | reproduction permise « à des fins d'information, d'étude ou de recherche » avec citation ; interdits : usage commercial, « l'extraction massive, la collecte automatisée (crawling ou scraping) », la « rediffusion automatisée » | **A limité** (téléchargement manuel), **C** (automatisation) [lu] |
| SNIS / DHIS2 (`snisrdc.com`) | santé de routine par zone et aire de santé | page de connexion seule ; formulaire de demande de compte | aucun texte | **C** [lu] |
| INSP (`insp.cd`) | rapports de situation Ebola quotidiens (`/sitrep/`), bulletin hebdomadaire du CNC (`/cnc/`), tableau de bord Tableau Public. Le SitRep n° 227 (27/12/2026, 11 pages) a été lu : tableau 1 par province (nouveaux cas, cas et décès confirmés cumulés, létalité, zones touchées) ; tableau 2 **par zone de santé** (cumuls et situation du jour) ; tableau 3, alertes par province. Les totaux du texte et des tableaux concordent | **PDF natif** (texte extractible) ; Tableau | « Tous droits réservés » | **B** [lu] |
| Annuaire des statistiques sanitaires 2023 (extranet OMS) | **à vérifier** : les termes « MSPLS / DSNIS » sont ceux du Burundi | PDF > 10 Mo | — | ? [nv] |
| **ITIE-RDC (`/open-data/`)** | recettes extractives 2020-2023, statistiques minières 2019-2023, **titres miniers du cadastre (CAMI)** (3 358 titres), 280 contrats miniers, 12 d'hydrocarbures, 54 forestiers | CSV, XLSX, JSON ; API | politique de données ouvertes (2017) : « Les données ITIE sont sous License open data ODC-By », citation de l'ITIE-RDC | **A** [lu] |
| ITIE internationale (`eiti.org`) | indicateurs extractifs nationaux | CSV, JSON | republication libre avec crédit | A [lu] |
| Ministère des Mines (`mines.gouv.cd`) | statistiques minières 2022 au 3e trimestre 2026 | PDF | « téléchargeables librement au format ouvert », mais pied de page « Tous droits réservés » | B [lu] |
| CAMI (`cami.cd`) | carte et rapports non lus | ? | « Copyright © 2026 Cadastre Minier RDC » | B ; voie propre : ITIE (A) |
| CENI | présidentielle 2023 et législatives partielles 2024 en consultation (`bosolo.ceni.cd`), sans export | HTML | aucune | B (manuel) ; D (en masse) [lu] |
| EPST, Agriculture | rien de récent en ligne (dernier annuaire EPST 2017-18) | — | — | D [sec] |
| Portail national de données ouvertes | `data.gouv.cd` sans DNS ; aucun décret d'application trouvé | — | — | D |

**INSP et ADR 0023 (point 6)** : les rapports de situation donnent la granularité retenue pour les épidémies (zone de
santé) dans un PDF natif, donc extractible sans OCR. Plusieurs zones ont de très petits effectifs (2 ou 3 cas) :
le masquage des petits effectifs s'applique. Les noms des responsables cités en fin de rapport ne sont pas repris.

Collecte automatisée à l'INSP (`insp.cd/robots.txt`, lu le 2026-12-29) : robots génériques autorisés
(`User-agent: *`, `Allow: /`), robots d'IA nommés exclus ; signal de contenu `search=yes, ai-train=no,
use=reference`, `ai-input` non précisé ; plan du site `sitemap.xml`. Aucune page de conditions d'utilisation ni
mentions légales dans le pied de page. Un script est donc admis, sous les règles du projet : une requête par jour
sur la liste des rapports, téléchargement des seuls nouveaux PDF, cache local, agent utilisateur `rdcdata-etl`,
aucun usage des PDF pour entraîner un modèle, et l'extraction relue (étape E8). Les séries construites à partir
de ces rapports sont téléchargeables, avec crédit et lien vers chaque rapport (ADR 0026).

**Corrections au rapport 03** : l'ITIE-RDC est sous ODC-By, pas « droits réservés » ; le cadastre minier est
disponible (par l'ITIE) ; le portail `ins.gouv.cd` existe ; l'annuaire sanitaire 2023 de l'extranet OMS est
peut-être celui du Burundi.

**Point d'attention sur la pauvreté** : le portail affiche une moyenne nationale de 68,00 %, « déduite des
provinces présentes dans le classeur », donc probablement une moyenne non pondérée par la population. Seuls les
26 chiffres provinciaux sont repris ; le chiffre national vient du rapport ECVM. La période n'est pas indiquée
(« dernière enquête ») : à confirmer contre le rapport ECVM 2024 avant publication.

### 3.1 ITIE-RDC en détail (lu le 2026-12-29)

Portail `https://www.itierdc.net/open-data/` : « Usage : données publiques », mise à jour du 29/12/2026, export
CSV, Excel et JSON pour six jeux. Licence : ODC-By selon la politique de données ouvertes de 2017 (le pied de page
« Tous droits réservés » est contredit par cette politique, qui prévaut).

| Jeu | Contenu | Accès | Granularité |
|---|---|---|---|
| Revenus extractifs | 2020-2023, USD, 2 secteurs, 107 flux (310 lignes) | export CSV ; API `/revenus/evolution?de=&a=` | national |
| Statistiques minières | 2019-2023, 4 substances, quantité et valeur des exportations (20 lignes) | export CSV ; API `/mines/production?annee=` | national |
| Titres miniers (CAMI) | 3 358 titres, 959 titulaires, nature, statut, dates, carrés, localisation | export CSV seulement | province, territoire, carré |
| Contrats miniers, d'hydrocarbures, forestiers | 280, 12 et 54 contrats, liens vers les documents | export CSV | contrat, province |

API publique `https://www.itierdc.net/api/v1` (OpenAPI 3.0.3, `/api/v1/openapi.yaml`, sans clé) : quatre routes
seulement (`/chiffres-cles?exercice=`, `/revenus/evolution`, `/mines/production`, `health`). Les titres et les
contrats ne passent que par les exports.

Points d'attention :
- la colonne `localisation` des titres n'est pas normalisée (« Haut-Katanga; Kipushi; … » ou « S3/28, Sud-Kivu »,
  orthographe « Tanganyka ») : rapprochement avec le registre territorial avant agrégation ;
- environ 115 titulaires n'ont pas de forme sociale et peuvent être des personnes physiques : rdcdata ne publie que
  des agrégats (titres par province, nature, statut), jamais la liste des titulaires (ADR 0016) ;
- fiches au catalogue : `itie-rdc.revenus-extractifs`, `itie-rdc.statistiques-minieres`, `itie-rdc.titres-miniers`
  (licence `ODC-By-1.0`, statut `prevu`).

### 3.2 BCC : ce qu'elle publie et comment s'en servir (lu le 2026-12-29)

`https://www.bcc.cd/statistiques` : tableaux de bord par secteur (extérieur, monétaire, réel) avec export CSV et
XLSX selon la fréquence et la période choisies ; cours de change quotidiens de 21 devises depuis janvier 2017. Les
mentions légales interdisent toute collecte par script : l'approche retenue (FMI et Banque mondiale en
automatique, export manuel de la BCC pour ce qu'elle seule publie, IPC par l'INS) est décrite dans l'ADR 0027,
avec le tableau de couverture du FMI pour la RDC.

**Vérification des codes du FMI contre la BCC** (listes de codes `CL_MFS_IR_INDICATOR` 2.1.0 et
`CL_MFS_MA_INDICATOR` 3.0.0, lues par l'API ; valeurs de la BCC lues sur ses pages, sans script) :

| Code FMI | Libellé FMI | FMI | BCC | Verdict |
|---|---|---|---|---|
| `MFS166_RT_PT_A_PT` | Monetary policy-related, Rate | 13,5 % (2026-M06) | taux directeur 13,5 % (2026-06) | identique |
| `MFS162_RT_PT_A_PT` | Lending Rate | 21,01 % (2026-M06) | débiteur crédits MN 21,01 % | identique |
| `MFS135_RT_PT_A_PT` | Deposit Rate | 8,35 % (2026-M06) | créditeur dépôts MN 8,35 % | identique |
| `NDMBM_MAI` | National Definitions of Money, Base Money | 12 507,29 Mds CDF (2026-M03) | base monétaire 12 507,29 | identique |
| `BM_MAI` (= `BMM5_SI`, M5) | Broad Money | 46 714,58 Mds CDF (2026-M03) | M2 45 737,13 | **différent (+2,1 %)** |

Le « Broad Money » du FMI n'est donc pas le M2 de la BCC : il sera publié sous son propre nom, et le M2 vient de
la BCC. La base monétaire est disponible au FMI jusqu'à 2026-M03 par `NDMBM_MAI` (et non 2024-M09 comme MFS_CBS).
Les valeurs de la BCC vont jusqu'à 2026-11 (taux) et 2026-12 (M2 : 55 734,62 Mds CDF).

**Premier export manuel de la BCC (2026-12-29) comparé au FMI sur tout l'historique commun** :

| Série | Mois communs | Résultat |
|---|---|---|
| Base monétaire | 226 (2007-06 → 2026-03) | identique (écart < 0,1 % sur tous les mois) |
| Taux directeur | 246 (2006-01 → 2026-06) | identique sauf 9 mois : 2007-03 à 2007-06, 2008-01, 2016-09, 2016-10 (mois de décision, convention de date différente), 2019-12 (BCC 9 %, FMI 14 %) et 2025-12 (BCC 17,5 %, FMI 15 %) |
| M2 (BCC) / Broad Money (FMI) | 227 | écart de −5,1 % à +0,2 % : agrégats différents, confirmé |
| Change USD/CDF | 106 (2017-01 → 2026-01) | moyenne des cours du jour de la BCC et moyenne du FMI concordantes, sauf 16 mois |
| Réserves | — | les « réserves nettes » de la BCC égalent la série de réserves du FMI (6,282 milliards USD en août 2024) |

Défauts trouvés :
- **BCC** : sept cours USD/CDF faux (3-5 juillet 2017, 2-5 juillet 2018, environ 920 CDF au lieu de 1 500 et
  1 625, valeurs identiques les deux années) ; exclus par une règle de contrôle (écart de plus de 15 % à la
  médiane des voisins) et signalés dans l'agrégat 13002.
- **FMI** : en 2023-04, 2023-05, 2023-07 et 2023-08, la « moyenne de période » et la « fin de période » sont
  inversées par rapport aux cours de la BCC (la moyenne du FMI égale le dernier cours du mois et inversement).
  D'autres mois de 2023-2025 diffèrent de 0,5 à 3 %, surtout en fin de période et pendant les mouvements rapides
  du franc (septembre-octobre 2025). Pour le change, la BCC est la référence (ADR 0027, point 5).
- Situation monétaire 2026-12 : dépôts et crédit au secteur privé identiques à 2026-11, mois probablement
  incomplet au moment de l'export.

### 3.3 Budget : transferts aux provinces (lu le 2026-12-29)

`https://budget.gouv.cd/execution-mensuelle/` renvoie vers une page par exercice (`/exercice-2019/` à
`/exercice-2026-2/`). Chaque mois publié contient un dossier `transfert/` avec quatre PDF : charges transférées
par province, par province et rubrique, par rubrique, par rubrique et province. Modèle d'adresse :
`/wp-content/uploads/execution/esb{année}/{mois}/transfert/esb_charges_trans_par_province.pdf`.

Disponibilité des transferts par province (pages de tous les exercices relues le 2026-12-29, une requête par
page) :

| Exercice | Situations « par province » publiées |
|---|---|
| 2019 | aucune |
| 2020 | juillet à décembre |
| 2021 | janvier à décembre sauf septembre |
| 2022 | les douze mois |
| 2023 | décembre seulement (plus janvier 2024, rangé sur la page 2023) |
| 2024 | les douze mois |
| 2025 | janvier, février, mars, juillet, août ; puis une situation « format FMI » au 31/12/2025 sans détail provincial |
| 2026 | mars, avril, juin, juillet, août, septembre |

PDF lu : exécution au 31/08/2025, situation provisoire (2 pages, produit par « Microsoft: Print To PDF »,
**texte extractible**, pas de scan). Une ligne par province (26, numérotées 01 à 26) et une ligne « Services
centraux », en CDF, cumul depuis janvier, six colonnes : crédits votés, prévisions linéaires, engagements,
liquidations, ordonnancements, paiements. Les sommes des lignes égalent le « TOTAL GENERAL » à quelques francs
près (arrondis) ; total des paiements : 3 889 milliards de CDF, dont 1 104 pour Kinshasa.

Conséquences :
- indicateur possible : transferts payés par province et par habitant, par exercice (décembre) ;
- les montants sont cumulés : un mois se déduit par différence entre deux situations ;
- « situation provisoire » : la version définitive peut différer ; garder la date de publication ;
- noms de provinces en majuscules (« VILLE-PROVINCE DE KINSHASA ») : rapprochement avec le registre territorial ;
- fiche au catalogue `budget.execution-transferts` (licence non spécifiée, `link_only`, ADR 0024).

**Extraction (agrégat 13003, 2026-12-29).** Sept situations retenues : décembre 2020 à 2024, août 2025 et
septembre 2026 ; crédits votés, engagements et paiements des 26 provinces (546 observations, statut
« provisoire »). La mise en page change selon l'année : page tournée de 90° en 2020 et 2022, colonnes
« Prév. Lin. » ou « Créd. Après Vir. », « Transfert » (2020-2021) ou « Paiements ». La lecture se fait donc sur la
position de chaque mot (pdfplumber) et non sur le texte brut, qui colle des colonnes voisines en 2021. Pour
chaque colonne, la somme des lignes doit égaler le TOTAL GENERAL (écart constaté : 5 CDF au plus) ; sinon l'ETL
s'arrête.

| Situation | Crédits votés | Engagements | Paiements | Part de Kinshasa dans les paiements | Provinces payées au-delà des crédits votés |
|---|---|---|---|---|---|
| 2020-12 | 2 055 | 2 443 | 2 104 | 28,7 % | 9 |
| 2021-12 | 2 530 | 2 823 | 2 564 | 26,2 % | 12 |
| 2022-12 | 4 059 | 3 224 | 2 979 | 23,2 % | 3 |
| 2023-12 | 6 646 | 3 744 | 3 369 | 21,8 % | 2 |
| 2024-12 | 7 426 | 4 181 | 3 599 | 23,9 % | 0 |
| 2025-08 | 5 944 | 5 110 | 3 889 | 28,4 % | 3 |
| 2026-09 | 6 564 | 6 387 | 4 541 | 28,1 % | 2 |

Milliards de CDF courants, total général (services centraux compris en 2025-2026). Le titre de la situation de
septembre 2026 porte la date « 31/09/2026 », qui n'existe pas ; seul le mois est retenu.

## 4. Voies internationales, plus sûres juridiquement

Chiffres officiels congolais republiés sous licence ouverte : OMS GHO (CC BY 4.0), WDI de la Banque mondiale
(CC BY 4.0), FMI (inflation, PIB, dette), API DHS (agrégats des 26 provinces), PAM sur HDX (prix des marchés),
ITIE. Aucun miroir sous licence ouverte n'a été trouvé pour la pauvreté ECVM.

## 5. Ce qui exige vraiment une entité ou une convention

1. **SNIS / DHIS2** : seule voie vers la santé de routine par zone de santé ; compte approuvé par le ministère,
   aucune condition publique. Un accès en lecture sur demande individuelle est possible [nv] ; une republication
   régulière appelle un accord écrit (étape E9).
2. **BCC en automatique** : interdit par ses mentions légales ; il faudrait un accord écrit. Alternatives
   automatisables : FMI (SDMX), portail de l'INS.
3. **Microdonnées** (ECVM, MICS, EDS) : jamais redistribuables ; des tableaux plus fins que la province exigent une
   convention avec l'INS.
4. **Données non publiées** de l'INS (projections, RGPH-2) : convention.

Ne demande **pas** d'ASBL : une confirmation écrite de l'INS (simple courriel personnel) que ses chiffres peuvent
être réutilisés avec citation ; elle ferait passer le portail de B à A.

## 6. Points que seul un juriste congolais peut trancher

1. Texte officiel de l'ordonnance-loi 26/015 : portée du visa statistique (collecte seule ou diffusion par des
   tiers), réserve du terme « statistique officielle », sanctions.
2. Portée de la seconde phrase de l'art. 7 de 86-033 sur des tableaux de chiffres (choix et disposition).
3. Arrêtés complétant les art. 15 et 17 du Code du numérique ; mise en place effective de l'APD et de l'autorité de
   régulation du numérique.
4. Valeur d'un « Tous droits réservés » sans conditions d'utilisation publiées.

## Sources

ins.gouv.cd (`/statistiques`, `/statistiques/pauvrete`, `/a-propos`) ; wipo.int/wipolex/fr/text/492193 ;
droitnumerique.cd (Code du numérique) ; PARIS21 (décret 09/45) ; acp.cd (ordonnance-loi 26/015) ;
bcc.cd/mentions-legales ; budget.gouv.cd ; snisrdc.com ; insp.cd ; itierdc.org/open-data et politique de données
ouvertes de 2017 (api.eiti.org) ; eiti.org ; mines.gouv.cd ; cami.cd ; bosolo.ceni.cd ; plan.gouv.cd ;
finances.gouv.cd.
