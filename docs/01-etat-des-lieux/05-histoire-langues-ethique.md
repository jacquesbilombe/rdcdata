# 05 — Histoire, ethnographie, langues et éthique

> Mission 05 de l'état des lieux de rdcdata.org. Rédigé le 2026-12-28.
> Convention : **[confirmé]** = vérifié sur une source officielle ou primaire lue ; **[source secondaire]** = lu
> sur une source secondaire (encyclopédie, résumé de presse, notice de bibliothèque) ; **[déduit / non vérifié]**
> = raisonnement ou connaissance générale non vérifiée pendant cette mission. Toute date marquée
> `~` ou `?` suit la syntaxe EDTF (voir § 2.3).

---

## 1. Résumé

1. L'histoire du territoire congolais peut être découpée en **8 grandes périodes** couvrant tout l'axe du temps
   (partition sans chevauchement, pour l'interface), plus des **périodes thématiques qui se chevauchent** (traites,
   guerres, royaumes). Les bornes anciennes sont incertaines et doivent être stockées en **EDTF (ISO 8601-2)**.
2. Les sources historiques ouvertes ont des **licences hétérogènes** : SlaveVoyages = domaine public pour les données
   issues des documents, **CC BY-NC 3.0 US pour les données imputées** ; Glottolog et D-PLACE = **CC BY 4.0** ;
   carte Murdock numérisée par N. Nunn = **licence non indiquée**. Une donnée NC ne peut pas être republiée sous une
   licence plus ouverte.
3. Le **recensement de 1984** a collecté « la nationalité (+ tribu pour les zaïrois) » (formulaire officiel lu par OCR) :
   les décomptes ethniques existent, ce qui rend la charte éthique indispensable. **rdcdata ne publiera aucun décompte
   ethnique**.
4. Modèle proposé : base D1 `history` séparée, tables `periode`, `evenement`, `lieu_historique`, `entite_politique`,
   `groupe_patrimonial` (sans colonne numérique), `source`/`citation`, `assertion` (pour garder des dates
   concurrentes), et un marqueur obligatoire `statut = 'reference_historique'`.
5. Langues : `fr` (source), `en`, `ln`, `sw` (contenu = swahili du Congo, `sw-CD`), **`ktu`** pour le kikongo ya leta
   (et non `kg`), **`lua`** pour le tshiluba (et non `lu`, qui est le luba-katanga). Dans CLDR 49 : `fr-CD` et `sw-CD`
   sont « modern », `ln` et `lu` existent mais sans niveau atteint, **`lua`, `ktu`, `kg` n'ont aucune donnée** →
   repli explicite obligatoire (un test Node montre un repli silencieux sur la locale du système).

---

## 2. Constats détaillés

### 2.1 Périodisation de l'histoire du territoire congolais

#### 2.1.1 Peuplement ancien et expansions bantoues

- **Seidensticker et al. 2021** (*Science Advances* 7(7), eabd8352) : 1 149 dates radiocarbone, 115 styles de céramique,
  726 sites de la forêt du bassin du Congo. Ils trouvent une première phase de peuplement au **Ier millénaire av. J.-C.**,
  un **effondrement démographique entre 400 et 600 apr. J.-C.**, puis un repeuplement plusieurs siècles plus tard.
  Les auteurs soutiennent un modèle de dispersion « spread-over-spread » (en vagues successives).
  [source secondaire : résumé et presse ; le texte intégral PMC7880602 a renvoyé une page reCAPTCHA, non contournée ;
  la version publiée sur science.org a renvoyé une erreur 403]. Une copie du PDF est hébergée par l'AfricaMuseum
  (https://www.africamuseum.be/publication_docs/Seidensticker%20et%20al%202021%20ScienceAdvances.pdf, non ouverte).
- **Débat sur l'itinéraire** : Grollemund et al. 2015 (*PNAS*) défendent un passage par des corridors de savane, tandis
  que Koile et al. 2022 (*PNAS*, 2112853119) défendent une **route à travers la forêt vers 4 400 ans BP**. Bostoen et al.
  2015 (*Current Anthropology*) mettent l'accent sur l'intervalle de la Sangha. [source secondaire : résultats de recherche ;
  pnas.org a renvoyé une erreur 403]. **Conséquence** : les bornes de la période « expansions bantoues » sont incertaines
  à plusieurs siècles près. Elles doivent être stockées avec `~` et la notice doit présenter le débat comme ouvert.

#### 2.1.2 Royaumes et formations politiques précoloniales

| Entité | Date retenue (EDTF) | Ce que disent les sources | Statut |
|---|---|---|---|
| Royaume Kongo | début `1380~` | Lukeni lua Nimi, premier manikongo, situé vers 1380–1420 ; arrivée de Diogo Cão à Mbanza Kongo en 1483 ; baptême de Nzinga a Nkuwu en 1491 ; bataille de Mbwila le 29 octobre 1665, suivie d'une guerre civile (1665–1709) et de l'abandon de Mbanza Kongo en 1678 | [source secondaire] EBSCO Research Starters, Universalis, Wikipedia |
| Royaume luba | `1585~` (ou `15XX`) | « Fin du XVIe s. » (Met Museum) ; 1585 (Wikipedia) ; d'autres auteurs avancent vers 1500 ou plus tôt | [source secondaire] |
| Empire lunda | `1600~` | Chibinda Ilunga (chasseur luba) apporte le modèle étatique luba vers 1600 (Met) ; existe jusqu'en 1887 environ | [source secondaire] |
| Royaume kuba | `1624~` ou `1625` | Shyaam a-Mbul a Ngoong : 1624 env. (Met), 1625 (Wikipedia) | [source secondaire] |

L'essai du Metropolitan Museum (https://www.metmuseum.org/essays/kingdoms-of-the-savanna-the-luba-and-lunda-empires)
a renvoyé une erreur HTTP 429 à la lecture directe. Les données ci-dessus viennent des extraits du moteur de recherche.
**Le volume V de l'*Histoire générale de l'Afrique* de l'UNESCO** (XVIe–XVIIIe s.) est la référence académique à
consulter pour fixer ces bornes. La page UNESCO a renvoyé une erreur `ECONNRESET` et n'a pas été lue.
**Constat de modélisation** : ces royaumes sont des **entités politiques avec une étendue dans le temps et l'espace**.
Ce ne sont pas des périodes de l'axe. Ils coexistent entre eux et avec les traites.

#### 2.1.3 Traites

- **Traite atlantique** : la région « Afrique centrale occidentale » des bases SlaveVoyages couvre les ports de la côte
  Loango–Angola. La base transatlantique couvre en gros 1514–1866 [déduit / non vérifié : la couverture exacte n'a pas
  été relue sur le site actuel, dont les pages sont générées par JavaScript].
- **Traite orientale (zanzibarite / swahili-arabe)** : Nyangwe (Maniema) est un grand marché d'ivoire et d'esclaves.
  Livingstone y est témoin d'un massacre le **15 juillet 1871**. La **guerre « arabe » (1892–janvier 1894)** oppose l'EIC
  aux forces de Sefu bin Hamid, fils de Tippu Tip. La justification « antiesclavagiste » de l'EIC est de la propagande,
  ce que la notice devra dire. [source secondaire : Wikipedia, Smithsonian Libraries blog ; à remplacer par une
  source académique].

#### 2.1.4 Période coloniale

- **Conférence de Berlin** : du 15 novembre 1884 au **26 février 1885** (signature de l'Acte général). La
  reconnaissance internationale de l'État indépendant du Congo (EIC) a lieu en 1885 et son nom est notifié le
  1er août 1885. L'EIC est la propriété personnelle de Léopold II, pas une possession belge. [source secondaire]
- **Annexion** : la Charte coloniale est votée par le Parlement belge le **18 octobre 1908** (EBSCO avance septembre 1908,
  date divergente). La Belgique prend la souveraineté le **15 novembre 1908**. [source secondaire, la divergence est notée]
- L'AfricaMuseum reconnaît qu'une partie de ses collections a été acquise dans des conditions « violentes,
  inéquitables ou de déséquilibre de pouvoir », surtout pendant l'EIC (1885–1908).
  (https://www.africamuseum.be/en/about_us/viewpoints, extrait de recherche) [source institutionnelle, extrait]

#### 2.1.5 Indépendance, crises, Zaïre, guerres, IIIe République

- **30 juin 1960** : indépendance. La sécession katangaise est proclamée moins de deux semaines plus tard (le 11 juillet
  1960 est la date usuelle, non confirmée par les sources lues). Réintégration en 1963 (janvier). [source secondaire :
  history.state.gov (extrait), archive UNHCR/Refworld]
- **24 novembre 1965** : coup d'État de Mobutu (certaines sources datent le coup au 25 et l'entrée en fonction au 24).
  **27 octobre 1971** : le pays devient le Zaïre. [source secondaire]
- **Guerres** : le rapport Mapping du HCDH (août 2010) documente **617 incidents** entre mars 1993 et juin 2003, en quatre
  périodes : mars 1993–juin 1996, juillet 1996–juillet 1998, août 1998–janvier 2000, janvier 2001–juin 2003.
  (https://digitallibrary.un.org/record/709895) [source institutionnelle, lue via extraits ; c'est le **cadre de
  référence à privilégier pour 1993–2003**]
- **Accord de Lusaka** : signé les 10, 30 et 31 juillet 1999. **Accord global et inclusif de Pretoria** : 17 décembre 2002
  (peaceagreements.org indique le 16). Le texte de la Présidence porte « Signé à Prétoria, le 17/12/2002 ».
  (https://www.presidence.cd/uploads/files/Annexe%20Accord%20Global%20et%20Inclusif.pdf, extrait) [source officielle, extrait]
- **Constitution du 18 février 2006**, révisée en 2011. Son article 1er dispose : « Sa langue officielle est le français.
  Ses langues nationales sont le kikongo, le lingala, le swahili et le tshiluba. »
  (https://axl.cefan.ulaval.ca/afrique/czaire.htm ; https://www.constituteproject.org/constitution/Democratic_Republic_of_the_Congo_2011)
  [confirmé sur la reproduction de l'Université Laval]
- Dates non vérifiées pendant la mission et à confirmer avant de figer l'axe : début de la 1re guerre (octobre 1996),
  prise de Kinshasa par l'AFDL (17 mai 1997), début de la 2e guerre (2 août 1998), installation du gouvernement de
  transition (30 juin 2003), passage à 26 provinces (2015). [déduit / non vérifié]

### 2.2 Données historiques ouvertes

#### 2.2.1 SlaveVoyages

- **Licences** (page légale de l'ancien site, https://legacy.slavevoyages.org/blog/legal) [confirmé] :
  - « Data drawn from historical documents is **public domain** » : les variables issues des documents d'archives sont
    sans restriction.
  - Les **données imputées** (marquées d'un astérisque `*` dans les bases trans-atlantique et intra-américaine) et
    **toutes les données de la page « Estimates »** sont sous **Creative Commons Attribution-Noncommercial 3.0 United
    States**.
  - Les textes, le glossaire et les PDF sont sous CC BY-NC 3.0 US. Le code est sous GPL v3 ou ultérieure. Les images,
    les cartes introductives (Yale University Press) et les essais ont des droits propres.
- **Incohérence** : la FAQ du site actuel (https://slavevoyages.org/blog/faqs) décrit, selon un extrait de recherche,
  une licence Attribution-NonCommercial unique qui couvrirait aussi les données historiques. La page elle-même est rendue
  en JavaScript et n'a pas pu être lue. **Le régime exact du site actuel reste à confirmer.**
- **African Origins** (https://slavevoyages.org/blog/downloads-african-origins) : la page est rendue en JavaScript et n'a
  pas été lue. La licence de ce jeu n'est **pas vérifiée**. Il s'agit de noms d'Africains libérés avec leur origine
  linguistique présumée : ce sont des **données personnelles historiques**, sensibles sur le plan mémoriel.
- **Pertinence pour la RDC** : les ports d'embarquement sont surtout hors du territoire actuel de la RDC (Loango, Cabinda,
  Malembo, Luanda ; Boma est l'exception). L'attribution à la RDC actuelle est donc **impossible de façon directe** :
  il faut parler de la « région d'Afrique centrale occidentale ». [déduit]

#### 2.2.2 D-PLACE / Ethnographic Atlas

- Dépôt de données `D-PLACE/dplace-data` sous **CC-BY-4.0**. Il faut citer à la fois la source d'origine (p. ex.
  Murdock pour l'EA) et Kirby et al. 2016, avec la version des données. (https://github.com/D-PLACE/dplace-data) [confirmé]
- Kirby et al. 2016, *PLOS ONE* 11(7) e0158391 (https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0158391)
  [confirmé, lu] :
  - EA : 1 291 sociétés. Chaque société est **un point** (lat/lon), avec une « année focale ». Répartition des années
    focales : **69 % entre 1900 et 1950**, 25 % au XIXe siècle, 3 % avant 1800, 2 % après 1950.
  - Biais reconnus par les auteurs : biais des codeurs et des ethnographes d'origine, frontières de « sociétés » variables
    d'une source à l'autre, surreprésentation de l'Afrique et de l'Amérique du Nord dans l'EA, une langue ne reflétant pas
    toujours une ascendance culturelle. Les **noms péjoratifs ont été remplacés** par des ethnonymes préférés.
- **Conséquence** : pour la RDC, l'EA décrit essentiellement des sociétés **telles qu'observées par l'ethnographie
  coloniale de 1900–1950**. C'est une source « référence historique », pas une description du présent.
- La page https://d-place.org/about a renvoyé une erreur 504 et n'a pas été lue.

#### 2.2.3 Glottolog

- **Glottolog 5.4**, licence **CC BY 4.0**. Citation : « Hammarström, Harald & Forkel, Robert & Haspelmath, Martin & Bank,
  Sebastian. Glottolog 5.4 » (https://glottolog.org/meta/cite) [confirmé]
- Lingala de Kinshasa : Glottocode `ling1263`, ISO `lin`, pays CD/CF/CG ; notice de « langue statutaire d'identité
  nationale ». (https://glottolog.org/resource/languoid/id/ling1263) [confirmé]
- Kituba (RDC) : Glottocode `kitu1246` (https://glottolog.org/glottolog?iso=ktu) [confirmé]
- Le filtre par pays (`?country=CD`) n'a rien renvoyé en lecture simple. Le décompte des langues de RDC dans Glottolog
  reste à extraire du dump CLDF (Glottolog est diffusé en CLDF sur Zenodo/GitHub, [déduit]). L'*Atlas linguistique du
  Zaïre* compte **221 langues, dont 186 bantoues** (cité par https://axl.cefan.ulaval.ca/afrique/czaire.htm) [source secondaire].

#### 2.2.4 Cartes ethnographiques historiques

- **Murdock (1959), « Tribal Map of Africa »**, numérisée par Nathan Nunn (version 2, février 2025, avec corrections de
  petits polygones). **Aucune licence n'est indiquée** sur la page de téléchargement d'après les extraits.
  La page de Nunn (https://nathannunn.arts.ubc.ca/data/) affiche une vérification de navigateur et n'a pas été lue.
  Une carte de la CIA (1996) fondée sur Murdock est dans le domaine public (https://purl.stanford.edu/ck382zz9006,
  extrait). [source secondaire]
  - Limites [déduit, appuyé par la littérature générale] : le titre « tribal » reflète le vocabulaire colonial. Les
    frontières sont nettes alors que les réalités sont des gradients et des zones mixtes. La datation est implicite
    (ethnographie coloniale). Les noms sont des exonymes, et la carte fige des identités fluides.
- **Olga Boone, *Carte ethnique du Congo, quart Sud-Est*** (MRAC, 1961, Annales Sciences humaines n° 37). La notice de
  la bibliothèque de l'AfricaMuseum la signale « not available for download ». Une carte typographiée de 1970 (RDC,
  Rwanda, Burundi) manque dans les archives. (https://www.africamuseum.be/de/research/discover/news/olga_boone ;
  Cambridge Core, notice) [source institutionnelle, extraits]. Le géocatalogue de l'AfricaMuseum liste une « Carte
  ethnographique de la RDC » (1961) dont l'auteur n'est pas confirmé (BE-RMCA-EARTHS-024187).
- **Van der Kerken** (*L'ethnie mongo*, 1944) : **aucune source numérisée n'a été trouvée** pendant la mission. [non vérifié]
- **Monographies des provinces de la RDC** (AfricaMuseum, sous la direction de J. Omasombo) : 15 volumes téléchargeables
  gratuitement (Maniema, Haut-Uele, Kwango, Sud-Ubangi, Kasaï-Oriental, Bas-Uele, Tanganyika, Mongala, Équateur,
  Haut-Katanga, Mai-Ndombe, Nord-Ubangi, Tshopo, Ituri, Sud-Kivu). **Aucune licence explicite** n'est indiquée. Les
  volumes couvrent la « société et culture » et la politique.
  (https://www.africamuseum.be/en/research/discover/publications/open-access/monographies-rdc) [confirmé]
  C'est la meilleure source récente pour des **notices patrimoniales par province**, citées et non reproduites.

#### 2.2.5 Statistiques coloniales et recensement de 1984

- **Enquête démographique par sondage 1955–1957** (dirigée notamment par A. Romaniuk) : plan stratifié, équipes
  d'enquêteurs congolais, synthèse publiée à Léopoldville en 1961, fascicules régionaux en 1957 (p. ex. Nord et Sud-Kivu ;
  Stanleyville et Haut-Uele). Elle montre une croissance de 2 à 2,5 % par an. Le formulaire de 1984 précise qu'environ
  **1/10e de la population** fut enquêté. [source secondaire + document officiel lu par OCR]
- **« Recensement » de 1970** : il s'agit d'un recensement **administratif**, distinct d'un recensement scientifique,
  selon la brochure officielle de 1984 [confirmé, OCR].
- **Recensement scientifique de la population, juillet 1984** (brochure et formulaire de l'INS, hébergés par IPUMS :
  https://international.ipums.org/international/resources/census_forms/africa/cd1984ef_congo_dr_enumeration_form.fr.pdf ;
  page scannée, lue par OCR local) [confirmé] :
  - nuit de référence du 30 juin au 1er juillet 1984, dénombrement du 1er au 15 juillet 1984 ;
  - base légale : Ordonnance-loi n° 013/80 du 5 septembre 1980, Ordonnance n° 0217/83 du 27 décembre 1983, Arrêté
    interdépartemental n° 84/001 (l'OCR lit « 64/001 » ; « 84 » est déduit) du 9 janvier 1984 ;
  - variables : nom, lien de parenté, sexe, résidence, âge, lieu de naissance, **« la nationalité (+ tribu pour les
    zaïrois) »**, état matrimonial, instruction, activité, profession, migration, survie des parents, fécondité,
    handicap ;
  - secret statistique imposé par l'Ordonnance-loi de 1980.
- Population totale de 1984 : environ **30,7 millions** d'après une source secondaire dont la mise en page est
  incomplète. Il faut la vérifier dans le volume I « Totaux définitifs » (INS, avec l'appui du PNUD/FNUAP).
  L'inventaire IREDA (CEPED) héberge des PDF : https://ireda.ceped.org/inventaire/ressources/cod-1984-rec-t1_totaux_definitifs.pdf
  (non ouvert). Découpage au moment du recensement : 9 Régions + Kinshasa, 27 Sous-Régions, 143 Zones rurales,
  737 Collectivités. [source secondaire]
- **Aucune microdonnée IPUMS** n'a été trouvée pour 1984 (seul le formulaire est en ligne). [source secondaire]
- Annuaires et rapports coloniaux (« Rapport annuel sur l'administration de la colonie du Congo belge » présenté aux
  Chambres, etc.) : il n'y a **pas d'inventaire en ligne vérifié pendant la mission**. [non vérifié]

### 2.3 Normes pour modéliser le temps historique

- **EDTF** (Library of Congress, spécification du 22 octobre 2018, modifiée le 4 février 2019 ; intégrée comme profil
  d'**ISO 8601-2:2019**) (https://lcnetdev.github.io/standards/datetime/edtf.html, miroir officiel GitHub de la LoC ;
  loc.gov a renvoyé une erreur 403) [confirmé] :
  - Niveau 0 : intervalles `1964/2008` et `2004-06/2006-08`.
  - Niveau 1 : qualificatifs **`?` (incertain), `~` (approximatif), `%` (les deux)** placés en fin de date
    (`1984?`, `2004-06~`) ; chiffres non spécifiés à droite (`201X`, `1985-04-XX`) ; intervalle ouvert `1985/..` ou
    inconnu `1985/` ; années négatives `-1985` ; années de plus de 4 chiffres `Y-170000002`.
  - Niveau 2 : ensembles `[1667,1668,1670..1672]` (« un parmi ») et `{...}` (« tous ») ; chiffres significatifs `1950S2` ;
    qualificatifs par composante `2004-?06-11` ; `X` à n'importe quelle position (`15XX-12-25`) ; trimestres `33`–`36`.
  - La forme étendue (avec tirets) est obligatoire.
- **Linked Places Format** v1.3 (World Historical Gazetteer, 24 juin 2024) : GeoJSON-LD. L'objet `when` porte des
  `timespans` avec `start`/`end` exprimés en `in` / `earliest` / `latest`, des `periods` nommées et une `certainty`
  (certain, less-certain, uncertain). Les noms de lieux ont leur propre `when` et des citations, et les relations sont
  datées. (https://github.com/LinkedPasts/linked-places-format) [confirmé]
- **PeriodO** : gazetteer de définitions de périodes, chacune attribuée à une source savante, dans le **domaine
  public**. (https://perio.do/en/) [confirmé]. Le modèle détaillé (bornes earliest/latest) n'a pas été relu.

### 2.4 Éthique

- **Principes fondamentaux de la statistique officielle de l'ONU** (Conférence des statisticiens européens 1991,
  Commission de statistique 1994, Assemblée générale résolution 68/261 du 29 janvier 2014). Principe 1 : pertinence,
  impartialité, égalité d'accès. Principe 3 : transparence des méthodes. Principe 4 : droit de **réagir aux
  interprétations erronées et aux mésusages**. Principe 6 : **confidentialité** des données individuelles. Principe 9 :
  normes internationales. (https://unstats.un.org/fpos/) [confirmé]
- **Principes CARE** pour la gouvernance des données autochtones (Carroll et al. 2020, *Data Science Journal* 19:43,
  doi 10.5334/dsj-2020-043) : **C**ollective benefit, **A**uthority to control, **R**esponsibility, **E**thics.
  Ils complètent FAIR (« Be FAIR and CARE »). (https://datascience.codata.org/articles/10.5334/dsj-2020-043/) [confirmé,
  intitulés des 4 principes ; sous-principes non relus]. Le site gida-global.org/care a renvoyé une erreur 404.
- **OCHA Data Responsibility Guidelines** (version de janvier 2025, PDF lu)
  (https://centre.humdata.org/data-responsibility-guidelines-2025/) [confirmé] :
  - Les **DII (Demographically Identifiable Information)** sont des données non personnelles qui permettent d'identifier
    des **groupes** par des facteurs démographiques, **« such as ethnicity, gender, age, occupation, religion, or
    location »**.
  - Les **données sensibles** sont celles dont la divulgation est susceptible de causer un préjudice (sanctions,
    discrimination) à des personnes ou à des **groupes**. Le contexte compte : « non-personal data in a sensitive
    context » ; la même donnée peut être plus ou moins sensible selon le contexte et dans le temps.
  - Outils : Information Sharing Protocol avec **classification de sensibilité des données**, évaluation d'impact,
    contrôle de divulgation statistique (sdcMicro).
    (https://centre.humdata.org/ufaqs/how-can-i-assess-and-manage-the-sensitivity-of-data-before-sharing-on-hdx) [confirmé]
- **Risques propres à la RDC** :
  - Le recensement de 1984 a collecté la « tribu » [confirmé]. Un décompte publié peut nourrir des revendications
    d'« autochtonie », de nationalité ou de représentation électorale [déduit].
  - Le rapport Mapping (1993–2003) traite explicitement des crimes contre des groupes ethniques et de la question
    controversée de la qualification de génocide [source institutionnelle, extrait].
  - Exemples connus de conflits à dimension identitaire, **à sourcer avant toute mention publique** : Ituri (Hema/Lendu),
    Kivu (Banyamulenge et Banyarwanda, question de la nationalité), Kasaï (Kamuina Nsapu, 2016–2017), Kwamouth/Mai-Ndombe
    (2022), Tanganyika (Twa/Luba). [déduit / non vérifié]
  - Les **peuples autochtones pygmées** relèvent directement des principes CARE. Une loi de protection de 2022 existe
    [non vérifié : référence exacte à confirmer].

### 2.5 Langues et i18n

#### 2.5.1 Codes (registre IANA des sous-étiquettes de langue, File-Date 2026-12-19, téléchargé et lu) [confirmé]

| Langue (Constitution) | Sous-étiquette BCP 47 | ISO 639-3 | Remarque du registre |
|---|---|---|---|
| Français (officielle) | `fr` | fra | — |
| Lingala | `ln` | lin | — |
| Swahili | `sw` (macrolangue) ; `swc` = « Congo Swahili » | swa / swc | `swc` est une langue de la macrolangue `sw` (extlang avec Preferred-Value `swc`) |
| Kikongo (national) = **kikongo ya leta** | **`ktu`** « Kituba (Democratic Republic of Congo) » | ktu | **Pas** membre de la macrolangue `kg` |
| Kikongo « kongo » (variétés kongo du Kongo-Central) | `kg` (macrolangue : kng Koongo, kwy, ldi) | kon | — |
| Tshiluba | **`lua`** « Luba-Lulua » | lua | Pas de code à 2 lettres |
| (à ne pas confondre) Luba-Katanga | `lu` | lub | Langue distincte du tshiluba |

- RFC 5646 § 4.1.1 et 4.1.2 : « The more specific encompassed language subtag SHOULD be used ». La macrolangue reste
  valide (`zh-HK` par exemple), et `sw-CD` est bien formée. (https://www.rfc-editor.org/rfc/rfc5646.html) [confirmé]
- Selon la notice Wikipedia (non primaire) et l'Université Laval, le « kikongo » de la Constitution correspond en
  pratique au **kituba / kikongo ya leta**, langue véhiculaire administrative du Kwilu et du Kwango (ex-Bandundu).
  La Constitution ne précise pas la variété de tshiluba. [source secondaire]

#### 2.5.2 Prise en charge CLDR / Intl

- `cldr-json` (version **CLDR 49**, publiée le 22 octobre 2026 ; 49.1 le même jour)
  (https://cldr.unicode.org/downloads/cldr-49 ; https://github.com/unicode-org/cldr-json) [confirmé] :
  - `coverageLevels.json` : `fr`, `fr-CD` = **modern** ; `sw`, `sw-CD` = **modern** ; `ln`, `ln-AO/CF/CG` =
    **undetermined** ; `lu` = undetermined. **`lua`, `ktu`, `kg` n'ont pas de locale.**
  - `defaultContent` : `ln-CD` et `lu-CD` sont le contenu par défaut de `ln` et `lu`. `sw` a pour défaut `sw-TZ`, d'où
    la nécessité d'utiliser **`sw-CD`** explicitement.
  - `likelySubtags` : `ln → ln-Latn-CD`, `lua → lua-Latn-CD`, `ktu → ktu-Latn-CD`, `kg → kg-Latn-CD`,
    `und-CD → fr-Latn-CD`.
  - Séparateurs : `ln`, `sw-CD` et `lu` utilisent la virgule décimale et le point comme séparateur de milliers ;
    `fr` utilise la virgule décimale et une espace. (https://www.unicode.org/cldr/charts/latest/by_type/numbers.symbols.html) [confirmé]
  - Le lingala dispose de noms de mois (« sánzá ya yambo »…), de noms de jours et de formats de date (`d MMMM y`).
    (https://www.unicode.org/cldr/charts/latest/summary/ln.html) [confirmé]
- **Test local Node 24.13 (ICU 77.1, CLDR 47)** [confirmé par exécution] :
  - `fr-CD` → « 28 décembre 2026 », `1 234 567,891` ;
  - `ln-CD` → « 28 sánzá ya zómi na míbalé 2026 », `1.234.567,891` ;
  - `sw-CD` → « 28 Desemba 2026 » ;
  - `lu-CD` → « 28 Ciswà 2026 » ;
  - **`lua-CD`, `ktu-CD`, `kg-CD` → `supportedLocalesOf` vide, et le formatage retombe silencieusement sur la locale du
    système (ici portugais : « 28 de dezembro de 2026 »)**.
- La disponibilité de ces locales dans le runtime **Cloudflare Workers (workerd)** n'a **pas été vérifiée** : aucune
  documentation trouvée. À tester en local avec `wrangler dev`, sans aucune commande `--remote`.

#### 2.5.3 Ressources de traduction et de terminologie

- **Glossaire TWB / CLEAR Global pour la RDC** (24 septembre 2021) : santé, nutrition, deuil, en français, swahili
  congolais, lingala, nande, mongo, ngombe, tshiluba et anglais. **Pas de kituba. Licence non vérifiée.**
  (https://translatorswithoutborders.org/twb-glossary-for-the-democratic-republic-of-congo) [source institutionnelle, extrait]
- **Rapport CLEAR Global / REACH 2024** : le swahili utilisé en RDC « diffère considérablement du swahili standard
  (côtier) », ce qui confirme le choix de `sw-CD`. [source institutionnelle, extrait]
- **TICO-19** : lingala et swahili congolais inclus (https://tico-19.github.io). **FLORES-200** : `lin_Latn`,
  `kon_Latn` (« Kikongo », **variété non précisée**, probablement pas le kituba), `lua_Latn`, `swh_Latn`. Le dépôt est
  archivé et remplacé par openlanguagedata/flores (oldi.org). (https://github.com/facebookresearch/flores/blob/main/flores200/README.md)
  [confirmé ; licence FLORES non relue]
- **Aucune terminologie statistique officielle** en lingala, swahili, kituba ou tshiluba n'a été trouvée
  (INS, UNTERM, etc.). [non trouvé]

---

## 3. Recommandations pour rdcdata.org

### Livrable (a) — Axe des périodes historiques proposé

Principes : identifiants **stables, ASCII et préfixés** (`per_…`). Les bornes canoniques sont en **EDTF**. Les bornes
normalisées (`*_min`, `*_max`, en année astronomique entière) servent au tri et aux index. Chaque borne est **justifiée
par une citation**. L'axe principal est une **partition** (niveau 1, sans chevauchement, utilisée par la frise de
l'interface). Les sous-périodes (niveau 2) et les périodes thématiques peuvent se chevaucher.

**Niveau 1 — axe principal (partition)**

| id | Début (EDTF) | Fin (EDTF) | Libellé FR | Libellé EN | Justification |
|---|---|---|---|---|---|
| `per_01_peuplements` | `..` | `1380~` | Peuplements anciens et expansions bantoues | Early settlement and Bantu expansions | Seidensticker 2021 ; Koile 2022 |
| `per_02_royaumes` | `1380~` | `1885-02-26` | Royaumes et sociétés précoloniales | Kingdoms and precolonial societies | Kongo vers 1380 ; Acte de Berlin |
| `per_03_eic` | `1885-02-26` | `1908-11-15` | État indépendant du Congo | Congo Free State | Acte général de Berlin ; reprise belge |
| `per_04_congo_belge` | `1908-11-15` | `1960-06-30` | Congo belge | Belgian Congo | Charte coloniale ; indépendance |
| `per_05_independance_crises` | `1960-06-30` | `1965-11-24` | Indépendance et crises (Ire République) | Independence and the Congo Crisis (First Republic) | — |
| `per_06_mobutu_zaire` | `1965-11-24` | `1997-05-17?` | Régime Mobutu et Zaïre (IIe République) | Mobutu regime and Zaire (Second Republic) | date de fin à confirmer |
| `per_07_guerres_transition` | `1997-05-17?` | `2006-02-18` | Guerres du Congo et transition | Congo Wars and transition | Constitution du 18/02/2006 |
| `per_08_troisieme_republique` | `2006-02-18` | `..` | IIIe République | Third Republic | intervalle ouvert |

**Niveau 2 — sous-périodes (rattachées à un parent ; chevauchement interdit entre sœurs)**

| id | Parent | Début | Fin | FR | EN |
|---|---|---|---|---|---|
| `per_01a_age_pierre` | per_01 | `..` | `-1000~` | Âges de la pierre | Stone Age |
| `per_01b_premier_peuplement_bantou` | per_01 | `-1000~` | `0400~` | Premières communautés bantoues de l'âge du fer | Early Iron Age Bantu communities |
| `per_01c_effondrement` | per_01 | `0400~` | `0600~` | Effondrement démographique en forêt | Rainforest population collapse |
| `per_01d_repeuplement` | per_01 | `0600~` | `1380~` | Repeuplement et premières chefferies | Resettlement and early chiefdoms |
| `per_06a_congo_mobutu` | per_06 | `1965-11-24` | `1971-10-27` | République démocratique du Congo sous Mobutu | DR Congo under Mobutu |
| `per_06b_zaire` | per_06 | `1971-10-27` | `1997-05-17?` | République du Zaïre | Republic of Zaire |
| `per_07a_premiere_guerre` | per_07 | `1996-10~` | `1997-05-17?` | Première guerre du Congo | First Congo War |
| `per_07b_entre_deux_guerres` | per_07 | `1997-05-17?` | `1998-08-02?` | Régime AFDL | AFDL regime |
| `per_07c_deuxieme_guerre` | per_07 | `1998-08-02?` | `2003-06-30?` | Deuxième guerre du Congo | Second Congo War |
| `per_07d_transition` | per_07 | `2003-06-30?` | `2006-02-18` | Transition (1+4) | Transition (1+4) |

Note : `per_07a` commence avant son parent (octobre 1996, sous le Zaïre). Le schéma doit donc autoriser une sous-période
qui **déborde** de son parent (règle : `parent` = rattachement principal, pas inclusion stricte), ou bien classer
`per_07a` en période thématique. **Décision à prendre** (voir § 5).

**Périodes thématiques (chevauchantes, `kind = 'thematique'`)**

| id | Début | Fin | FR | EN |
|---|---|---|---|---|
| `thm_traite_atlantique` | `15XX` (≈ `1500~`) | `1867~` | Traite atlantique (Afrique centrale occidentale) | Atlantic slave trade (West Central Africa) |
| `thm_traite_orientale` | `1840~` | `1894-01` | Traite orientale (zanzibarite) | East African (Zanzibari) slave trade |
| `thm_guerre_arabe` | `1892` | `1894-01` | Campagnes de l'EIC contre les commerçants zanzibarites | Congo–Arab War |
| `thm_secession_katanga` | `1960-07-11?` | `1963-01` | Sécession du Katanga | Katanga secession |
| `thm_mapping_1993_2003` | `1993-03` | `2003-06` | Période couverte par le rapport Mapping | Mapping Report period |

**Entités politiques historiques** (dans la table `entite_politique`, pas dans l'axe) : `pol_kongo` (`1380~/1914?`),
`pol_luba` (`1585~` ou `[1500~,1585]`), `pol_lunda` (`1600~/1887~`), `pol_kuba` (`[1624,1625]/..`), puis d'autres (Kazembe,
Yeke/Msiri, Loango, Tio, Zande, Mangbetu…) à sourcer.

Chaque période doit aussi recevoir un lien **PeriodO** (période existante ou nouvelle contribution) et un **QID Wikidata**
quand il existe. C'est ce qui permet l'interopérabilité.

### Livrable (b) — Modèle de données historique

Une base **D1 dédiée `history`**, conforme au principe « une base par thème ». Elle reste physiquement séparée des
indicateurs actuels. Schéma SQLite indicatif :

```sql
-- Sources et citations (communes à tout le thème)
CREATE TABLE source (
  id TEXT PRIMARY KEY,               -- 'src_seidensticker_2021'
  csl_json TEXT NOT NULL,            -- notice bibliographique CSL-JSON
  type TEXT NOT NULL,                -- article|livre|archive|jeu_de_donnees|carte|rapport|tradition_orale
  licence TEXT,                      -- SPDX quand possible ('CC-BY-4.0','CC-BY-NC-3.0-US','PDM', NULL=inconnue)
  url TEXT, doi TEXT, consulte_le TEXT,
  perspective TEXT                   -- 'coloniale'|'academique'|'communautaire'|'institutionnelle' (biais assumé)
);
CREATE TABLE citation (
  id INTEGER PRIMARY KEY,
  source_id TEXT NOT NULL REFERENCES source(id),
  cible_type TEXT NOT NULL,          -- 'periode'|'evenement'|'lieu'|'entite'|'groupe'|'assertion'|'serie'
  cible_id TEXT NOT NULL,
  localisation TEXT,                 -- 'p. 12', 'fig. 3', 'vol. I, tab. 4'
  note TEXT                          -- paraphrase ; jamais de long extrait protégé
);

-- Périodes (axe + thématiques)
CREATE TABLE periode (
  id TEXT PRIMARY KEY,               -- 'per_03_eic'
  parent_id TEXT REFERENCES periode(id),
  niveau INTEGER NOT NULL,           -- 1 = axe principal (partition), 2 = sous-période
  kind TEXT NOT NULL,                -- 'axe'|'sous_periode'|'thematique'
  debut_edtf TEXT NOT NULL, fin_edtf TEXT NOT NULL,   -- canonique (EDTF niveau ≤ 2)
  debut_min INTEGER, debut_max INTEGER,               -- année astronomique (−999 = 1000 av. J.-C.)
  fin_min INTEGER, fin_max INTEGER,                   -- NULL si ouvert ('..')
  ordre INTEGER NOT NULL,
  periodo_uri TEXT, wikidata_qid TEXT
);

-- Lieux historiques (Linked Places Format en R2 pour les géométries)
CREATE TABLE lieu_historique (
  id TEXT PRIMARY KEY,               -- 'lieu_mbanza_kongo', 'lieu_nyangwe'
  type TEXT NOT NULL,                -- ville|marche|port|poste_colonial|district_colonial|province_coloniale|region_1984|site_archeo
  lon REAL, lat REAL, incertitude_m INTEGER,
  geom_r2_key TEXT,                  -- FeatureCollection LPF (when, names, relations)
  when_edtf TEXT,
  wikidata_qid TEXT, geonames_id TEXT, whg_id TEXT
);
CREATE TABLE lieu_nom (              -- noms datés : Léopoldville → Kinshasa, Stanleyville → Kisangani
  lieu_id TEXT REFERENCES lieu_historique(id), nom TEXT, langue TEXT, when_edtf TEXT,
  type TEXT                          -- 'officiel'|'endonyme'|'exonyme_colonial'|'variante'
);
CREATE TABLE lieu_lien_actuel (      -- passerelle vers les P-codes COD-AB (sans fusion des tables)
  lieu_id TEXT, pcode TEXT, relation TEXT,   -- 'dans'|'chevauche'|'approx'|'successeur'
  methode TEXT                       -- 'jointure_spatiale_etl'|'manuelle'
);

-- Entités politiques (royaumes, EIC, provinces coloniales…)
CREATE TABLE entite_politique (
  id TEXT PRIMARY KEY, type TEXT, debut_edtf TEXT, fin_edtf TEXT,
  debut_min INTEGER, debut_max INTEGER, fin_min INTEGER, fin_max INTEGER,
  geom_r2_key TEXT, wikidata_qid TEXT
);

-- Événements datés
CREATE TABLE evenement (
  id TEXT PRIMARY KEY,               -- 'evt_1885_acte_berlin'
  type TEXT NOT NULL,                -- vocabulaire contrôlé : traite|accord|bataille|massacre|reforme_admin|recensement|epidemie…
  date_edtf TEXT NOT NULL,
  debut_min INTEGER, debut_max INTEGER, fin_min INTEGER, fin_max INTEGER,
  precision TEXT,                    -- 'jour'|'mois'|'annee'|'decennie'|'siecle'|'millenaire'
  sensibilite TEXT NOT NULL DEFAULT 'faible'  -- faible|moderee|elevee (grille § charte)
);
CREATE TABLE evenement_lieu (evenement_id TEXT, lieu_id TEXT, role TEXT);
CREATE TABLE evenement_periode (evenement_id TEXT, periode_id TEXT);

-- Assertions concurrentes (Kuba 1624 vs 1625 ; Pretoria 16 vs 17/12/2002)
CREATE TABLE assertion (
  id INTEGER PRIMARY KEY,
  cible_type TEXT, cible_id TEXT, propriete TEXT,   -- 'debut_edtf', 'fin_edtf', 'date_edtf'…
  valeur TEXT NOT NULL, source_id TEXT NOT NULL REFERENCES source(id),
  preferee INTEGER NOT NULL DEFAULT 0, justification TEXT
);

-- Patrimoine ethnolinguistique : AUCUNE colonne numérique de population
CREATE TABLE groupe_patrimonial (
  id TEXT PRIMARY KEY,               -- 'grp_kuba'
  endonyme TEXT NOT NULL,            -- nom que le groupe se donne
  glottocodes TEXT,                  -- JSON ['kuba1249', …] (lien vers les langues, pas d'équation langue = ethnie)
  dplace_society_ids TEXT,           -- JSON
  wikidata_qid TEXT
);
CREATE TABLE groupe_nom (            -- exonymes historiques, dont péjoratifs (masqués par défaut)
  groupe_id TEXT, nom TEXT, type TEXT, pejoratif INTEGER DEFAULT 0, source_id TEXT
);
CREATE TABLE groupe_aire_historique (-- aire SELON une carte datée, jamais « la vérité »
  groupe_id TEXT, source_id TEXT NOT NULL, carte_annee_edtf TEXT NOT NULL,
  geom_r2_key TEXT, avertissement_id TEXT NOT NULL
);

-- Séries numériques historiques (1955-57, 1984, annuaires coloniaux)
CREATE TABLE serie_historique (
  id TEXT PRIMARY KEY, indicateur_ref TEXT,           -- concept harmonisé si comparable
  statut TEXT NOT NULL CHECK (statut = 'reference_historique'),
  unite_geo TEXT,                                     -- 'region_1984', 'district_1955'…
  periode_edtf TEXT NOT NULL, source_id TEXT NOT NULL
);
CREATE TABLE observation_historique (
  serie_id TEXT, lieu_id TEXT, periode_edtf TEXT, valeur REAL,
  qualite TEXT                                        -- 'publie'|'estime'|'reconstitue'
);
```

Règles associées :

1. Les **EDTF sont la valeur canonique**. Les colonnes `*_min/*_max` sont calculées par l'ETL Python (bibliothèque
   `edtf` sur PyPI ; sa couverture du niveau 2 est à vérifier) et testées en CI : `debut_min ≤ debut_max ≤ fin_min ≤ fin_max`,
   pas de chevauchement au niveau 1.
2. Les séries historiques gardent leur **découpage d'époque** (régions de 1984, districts coloniaux). Le rattachement aux
   P-codes actuels passe uniquement par `lieu_lien_actuel`, avec une relation explicite. **Aucune série historique n'est
   écrite dans les tables `observations` des bases `population`, `health` ou `economy`.**
3. L'API sert l'histoire sous un **espace de noms distinct** (p. ex. `/v1/histoire/...`). Chaque réponse porte
   `"statut": "reference_historique"` et un badge est affiché dans l'interface.
4. Les géométries historiques sont stockées en **Linked Places Format** (GeoJSON-LD) dans R2. Cela les rend
   interopérables avec le World Historical Gazetteer.

### Livrable (c) — Charte éthique rdcdata (courte)

1. **Pas de décompte ethnique.** rdcdata ne publie aucun effectif, pourcentage, classement ou carte choroplèthe de
   population par ethnie ou « tribu », quelle que soit la source (y compris le recensement de 1984). Le schéma l'impose :
   `groupe_patrimonial` n'a pas de colonne numérique. *Fondement : DII = données sensibles (OCHA 2025) ; principe 6 de
   l'ONU.*
2. **Patrimoine, pas politique.** Les groupes sont présentés par leur langue, leur histoire, leurs arts et leurs aires
   **historiques datées et sourcées** (« selon Murdock 1959 », « selon Boone 1961 »). Ils ne sont jamais présentés par
   leur poids démographique ou électoral, ni projetés sur les provinces actuelles comme une appartenance.
3. **Les cartes historiques sont des documents, pas des frontières.** Chaque carte ethnographique porte son auteur, sa
   date et son contexte colonial. Elle utilise des contours flous ou des hachures et un avertissement standard. Elle ne
   sert jamais à des jointures avec des indicateurs actuels.
4. **Endonymes d'abord.** On affiche le nom que le groupe se donne. Les exonymes coloniaux sont conservés pour la
   recherche, et les termes péjoratifs sont masqués par défaut (à l'image de la pratique de D-PLACE).
5. **Séparation stricte** entre « référence historique » et indicateurs actuels : base distincte, API distincte, badge
   visible. Pas de série « 1955 → 2025 » sans rupture de série signalée.
6. **Violences de masse : citer, ne pas quantifier soi-même.** Pour 1993–2003, on renvoie au rapport Mapping du HCDH.
   rdcdata ne publie aucun bilan propre par groupe, ni de qualification juridique (génocide, etc.) non établie par une
   juridiction ou un organe de l'ONU.
7. **Pas de géolocalisation fine d'événements sensibles récents** (moins de 20 ans, Est du pays). Ces événements sont
   agrégés au moins au niveau de la province. *Fondement : OCHA, sensibilité selon le contexte et dans le temps.*
8. **Évaluation de sensibilité avant publication.** Chaque jeu de données reçoit un niveau (faible / modéré / élevé)
   inspiré de la classification OCHA, et un jeu « élevé » exige une relecture humaine nommée. *Fondement : OCHA ISP.*
9. **Peuples autochtones (pygmées).** Les principes CARE s'appliquent : bénéfice collectif, consultation
   d'organisations représentatives avant publication de contenus les concernant, et droit de demander une correction
   ou un retrait.
10. **Droit de réponse et de correction.** Un formulaire public de signalement est mis en place, avec un journal des
    corrections. rdcdata exerce le droit, prévu par le principe 4 de l'ONU, de **commenter les mésusages** de ses
    données.
11. **Licences respectées.** Une donnée NC (SlaveVoyages imputées et estimations) reste NC et étiquetée comme telle.
    Une donnée sans licence (carte Nunn, monographies) n'est **pas redistribuée** : on la cite et on y renvoie par lien.
12. **Pluralité des récits.** Les traditions orales et les sources congolaises sont citées au même titre que les sources
    coloniales. Le champ `source.perspective` rend le biais visible.

### Livrable (d) — Stratégie i18n

1. **Locales publiées et étiquettes** : `fr` (langue source, repli final), `en`, `ln`, `sw-CD` (étiquette d'interface
   `sw`, contenu en swahili du Congo ; ne pas utiliser `sw` seul pour le formatage, car il donne `sw-TZ`), puis en
   phase 2 **`ktu`** (kikongo ya leta) et **`lua`** (tshiluba). **Ne jamais utiliser `kg` ni `lu`** pour ces deux
   langues : ce sont respectivement la macrolangue kongo et le luba-katanga (registre IANA).
2. **URL** : `/{locale}/…` avec `fr`, `en`, `ln`, `sw`, `ktu`, `lua`, et des `hreflang` BCP 47 (`sw-CD`, `ktu`, `lua`).
3. **Formatage** : `Intl` avec une **liste de repli explicite**, jamais la valeur par défaut du runtime. Par exemple
   `ktu → [ktu, fr-CD]`, `lua → [lua, fr-CD]`, `ln → [ln-CD, fr-CD]`. On vérifie `supportedLocalesOf` au démarrage et on
   journalise les replis. Pour `ktu` et `lua`, les noms de mois et de jours sont fournis par **nos propres tables
   relues**, à défaut les dates sont au format numérique `d/M/y`. Les nombres suivent la convention `fr-CD` (décision
   à confirmer avec des locuteurs ; CLDR `ln`/`sw-CD` utilise le point pour les milliers, ce qui est source d'ambiguïté :
   à trancher).
4. **Deux couches de traduction** :
   - **Interface** : fichiers ICU MessageFormat versionnés dans le dépôt (`locales/fr.json`, …), relus par pull request.
   - **Contenu** (libellés d'indicateurs, périodes, notices) : une table générique dans chaque base D1 (ou une base
     `i18n` commune) :
     ```sql
     CREATE TABLE traduction (
       entite_type TEXT, entite_id TEXT, champ TEXT, locale TEXT,
       texte TEXT NOT NULL,
       statut TEXT NOT NULL,      -- 'source'|'automatique'|'brouillon'|'relu'|'valide'
       hash_source TEXT NOT NULL, -- empreinte du texte FR au moment de la traduction → détection d'obsolescence
       traducteur TEXT, relecteur TEXT, relu_le TEXT, methode TEXT,  -- 'humain'|'mt:<moteur>'|'mt+post-edition'
       PRIMARY KEY (entite_type, entite_id, champ, locale)
     );
     ```
     Le libellé « traduction automatique non relue » est affiché tant que `statut < 'relu'`. Les contenus de niveau de
     sensibilité « élevé » (charte, point 8) ne sont **jamais publiés en traduction automatique**.
5. **Glossaire terminologique statistique** (`terme(concept_id, locale, terme, definition, statut, source)`) relié aux
   concepts SDMX et aux indicateurs. On l'amorce à partir du glossaire TWB/CLEAR Global (si la licence le permet), de
   CLDR (noms de pays, de mois) et de Wikidata. On le fait valider par des linguistes (universités de Kinshasa et de
   Lubumbashi, ISP ; [déduit]).
6. **Traduction automatique** : FLORES-200 et NLLB couvrent `lin`, `lua` et `swh`, mais `kon` n'est pas le kituba et
   `swh` n'est pas le swahili du Congo. La traduction automatique n'est donc qu'un **brouillon**, jamais un texte publié
   comme relu.
7. **Les noms propres ne se traduisent pas** : les noms de lieux viennent de `lieu_nom` (datés et par langue), les
   noms de groupes de `groupe_nom`.

---

## 4. Risques et points d'attention

- **Instrumentalisation ethnique** : les données de 1984 (« tribu ») et les cartes coloniales peuvent servir à des
  revendications d'autochtonie ou de nationalité, en particulier dans l'Est. C'est un risque majeur de réputation et de
  sécurité. Parade : charte points 1 à 3 et contrainte dans le schéma.
- **Biais coloniaux des sources** : EA/D-PLACE (69 % des années focales entre 1900 et 1950), Murdock, Boone, Tervuren.
  Ce sont des sources « référence historique » à contextualiser, pas à présenter comme neutres.
- **Licences** : la clause NC de SlaveVoyages est incompatible avec une republication commerciale par des tiers ; la carte
  de Nunn et les monographies MRAC n'ont pas de licence ; la licence du glossaire TWB est inconnue. Le code
  Apache-2.0 du dépôt ne couvre pas ces données, et les deux régimes doivent être séparés dans le dépôt
  (`LICENSE` pour le code, licences par jeu de données).
- **Dates incertaines et contestées** : les bornes anciennes varient de plusieurs siècles (débat sur l'expansion
  bantoue) ; certaines dates récentes divergent selon les sources (Charte coloniale en septembre ou en octobre 1908 ;
  Pretoria le 16 ou le 17 décembre 2002). Parade : table `assertion`.
- **Localisation technique** : repli silencieux d'`Intl` sur la locale du système (constaté) ; prise en charge de `ln`
  dans workerd non vérifiée ; `sw` donne `sw-TZ` par défaut.
- **Ambiguïté sur le « kikongo »** : publier en `kg` alors que le texte est en kituba, ou l'inverse, crée une erreur
  d'étiquetage durable. Il faut décider de la variété avec des locuteurs.
- **Accès aux sources** : plusieurs pages clés (UNESCO, PMC, PNAS, loc.gov, d-place.org/about, Nunn) étaient
  inaccessibles aux outils automatiques. Plusieurs affirmations reposent donc sur des extraits ou des sources
  secondaires (voir § 6).

## 5. Questions ouvertes

1. Borne de début de l'EIC : 26 février 1885 (Acte de Berlin), 1er juillet 1885 (proclamation à Vivi) ou 1er août 1885
   (notification) ? La proposition retient le 26 février, à valider par un historien.
2. Sous-périodes qui débordent de leur parent (`per_07a_premiere_guerre`, qui commence sous le Zaïre) : faut-il autoriser
   ce débordement ou les déplacer vers les périodes thématiques ?
3. Le régime de licence actuel de SlaveVoyages (FAQ du nouveau site) et la licence d'African Origins sont à vérifier.
4. Peut-on obtenir les volumes du recensement de 1984 (INS, IREDA/CEPED) et sous quelle licence ? Faut-il ne publier que
   les tableaux non ethniques (âge, sexe, région) ?
5. Quelle variété de « kikongo » (kituba `ktu` ou kikongo du Kongo-Central `kng`) et quelle variété de tshiluba
   (luba-kasaï `lua`) adopter ? À valider par des locuteurs et l'Académie / les universités.
6. Quels séparateurs de nombres pour `ln` et `sw-CD` (CLDR : point pour les milliers) face au `fr-CD` (espace) ?
   Faut-il harmoniser sur `fr-CD` pour toutes les locales congolaises ?
7. Que prend en charge `Intl` dans workerd (locales ICU embarquées) ? À tester localement.
8. Comité éthique : qui relit les contenus de sensibilité « élevée » (historiens congolais, organisations de peuples
   autochtones) ?
9. Faut-il contribuer l'axe de périodes à PeriodO (domaine public), ce qui le rendrait citable ?
10. Il reste à confirmer, avec une source primaire, les dates de 1996–2006 marquées `?` et la date de la loi de 2022
    sur les peuples autochtones pygmées.

## 6. Sources

| URL | Statut |
|---|---|
| https://legacy.slavevoyages.org/blog/legal | lue |
| https://www.slavevoyages.org/about/about#legal | inaccessible (rendu JavaScript, titre seul) |
| https://slavevoyages.org/blog/faqs | inaccessible (JavaScript) ; extrait de recherche seulement |
| https://slavevoyages.org/blog/downloads-african-origins | inaccessible (JavaScript) |
| https://github.com/D-PLACE/dplace-data | lue |
| https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0158391 | lue |
| https://d-place.org/about | inaccessible (HTTP 504) |
| https://glottolog.org/meta/cite | lue |
| https://glottolog.org/resource/languoid/id/ling1263 | lue |
| https://glottolog.org/glottolog?iso=ktu | lue |
| https://glottolog.org/glottolog/language?country=CD | lue (aucune ligne renvoyée) |
| https://lcnetdev.github.io/standards/datetime/edtf.html | lue |
| https://www.loc.gov/standards/datetime/ et /edtf.html | inaccessibles (HTTP 403) |
| https://github.com/LinkedPasts/linked-places-format | lue |
| https://perio.do/en/ | lue |
| https://unstats.un.org/fpos/ | lue |
| https://datascience.codata.org/articles/10.5334/dsj-2020-043/ | lue (4 principes ; sous-principes absents de l'extrait) |
| https://www.gida-global.org/care | inaccessible (HTTP 404) |
| https://centre.humdata.org/data-responsibility-guidelines-2025/ | lue (page d'annonce) |
| https://data.humdata.org/dataset/2048a947-5714-4220-905b-e662cbcd14c8/resource/8bc5b848-8ece-4f1f-a78b-18dd972bb21a/download/data-responsibility-guidelines-2025.pdf | lue (texte extrait par pdftotext) |
| https://centre.humdata.org/ufaqs/how-can-i-assess-and-manage-the-sensitivity-of-data-before-sharing-on-hdx | lue |
| https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry | lue (téléchargée, File-Date 2026-12-19) |
| https://iso639-3.sil.org/code/ktu ; /kon ; /swa ; /lua | lues |
| https://www.rfc-editor.org/rfc/rfc5646.html | lue (§ 2.2.2, 3.1.7, 4.1.1, 4.1.2) |
| https://www.unicode.org/cldr/charts/latest/supplemental/locale_coverage.html | lue |
| https://www.unicode.org/cldr/charts/latest/by_type/numbers.symbols.html | lue |
| https://www.unicode.org/cldr/charts/latest/summary/ln.html | lue (premiers 100 000 caractères) |
| https://cldr.unicode.org/downloads/cldr-49 | lue |
| https://raw.githubusercontent.com/unicode-org/cldr-json/main/cldr-json/cldr-core/ (likelySubtags, defaultContent, availableLocales, coverageLevels) | lues (CLDR 49) |
| https://axl.cefan.ulaval.ca/afrique/czaire.htm | lue (premiers 100 000 caractères) |
| https://github.com/facebookresearch/flores/blob/main/flores200/README.md | lue |
| https://www.africamuseum.be/en/research/discover/publications/open-access/monographies-rdc | lue |
| https://international.ipums.org/international/resources/census_forms/africa/cd1984ef_congo_dr_enumeration_form.fr.pdf | lue (OCR local de pages scannées : pages 1 à 4) |
| https://ghdx.healthdata.org/node/3162 | inaccessible (HTTP 403) |
| https://nathannunn.arts.ubc.ca/data/ | inaccessible (vérification de navigateur) |
| https://www.metmuseum.org/essays/kingdoms-of-the-savanna-the-luba-and-lunda-empires | inaccessible (HTTP 429) ; extraits de recherche |
| https://www.unesco.org/en/general-history-africa | inaccessible (ECONNRESET) |
| https://pmc.ncbi.nlm.nih.gov/articles/PMC9372543 et PMC7880602 | inaccessibles (reCAPTCHA, non contourné) |
| https://www.science.org/doi/10.1126/sciadv.abd8352 ; https://www.pnas.org/doi/10.1073/pnas.2112853119 | inaccessibles (HTTP 403) |
| https://www.britannica.com/place/Democratic-Republic-of-the-Congo/History | inaccessible (bloqué) |
| Extraits de moteur de recherche (non lus en entier) : digitallibrary.un.org/record/709895 (rapport Mapping) ; presidence.cd (Accord global et inclusif) ; peaceagreements.org/394 ; ireda.ceped.org (recensement 1984) ; africamuseum.be (Olga Boone, viewpoints, catalogue Romaniuk) ; translatorswithoutborders.org (glossaire RDC) ; clearglobal.org (rapport MSNA 2024) ; tico-19.github.io ; Wikipedia et EBSCO (EIC, Charte coloniale, Kongo, Luba, Lunda, Kuba, guerre arabe, Zaïre) ; eurekalert.org (Seidensticker 2021) | extraits seulement |
