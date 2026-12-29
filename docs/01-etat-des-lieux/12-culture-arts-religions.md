# 12 — Culture, arts, religions, pensée, patrimoine, histoire des peuples, sciences et techniques : sources et modèle « connaissance »

> Mission 12 de l'état des lieux de rdcdata.org. Rédigé le 2026-12-28. Complète le rapport 05 (histoire, langues,
> éthique) sans le répéter : la **charte éthique du rapport 05 (§ 3, livrable c) s'applique intégralement** ici.
> Convention reprise du rapport 05 : **[confirmé]** = vérifié sur une source officielle ou primaire lue ;
> **[source secondaire]** = extrait de moteur de recherche, presse, encyclopédie ou notice ; **[déduit / non vérifié]**
> = raisonnement ou connaissance générale non vérifiée pendant cette mission. Les dates suivent EDTF (rapport 05 § 2.3).

---

## 1. Résumé

1. La culture n'est pas une série statistique : elle se modélise comme un **graphe d'entités** (personne, œuvre, lieu,
   organisation, tradition, plat, événement, concept, technique, artefact…) aligné sur **Wikidata (QID)** et
   **schema.org**, stocké dans une base **D1 `rdcdata-connaissance`** séparée et relié aux statistiques par les P-codes.
2. Les **métadonnées** sont largement ouvertes (CC0 : Wikidata, Met, Smithsonian, Europeana, MusicBrainz « core »,
   Discogs ; Licence ouverte : BnF). Les **médias** et les **textes** le sont rarement (AfricaMuseum et British Museum
   en NC-SA, quai Branly réservé, UNESCO sur autorisation, enregistrements musicaux sous droits) → règle : **on publie
   les métadonnées, on héberge seulement le CC0 / domaine public, on renvoie par lien pour le reste**.
3. **Religion** : l'EDS-RDC III 2023-2024 pose la question 130 (9 modalités, dont kimbanguiste, musulmane, église de
   réveil) ; le rapport publié ne donne qu'une répartition **nationale** en 7 catégories regroupées (femmes : 39,1 %
   « église non dénominationnelle », 27,4 % protestante, 23,7 % catholique). Sujet sensible (DII selon OCHA) :
   national ou provincial seulement, jamais de carte fine.
4. **D-PLACE** : la contradiction 03/05 s'explique. L'ancien dépôt `dplace-data` est en CC BY 4.0, mais le dépôt actuel
   `dplace-cldf` et l'Ethnographic Atlas v3.2.1 (Zenodo, 13/11/2025) sont en **CC BY-NC 4.0** → classe « non commerciale ».
5. Droit congolais (Ordonnance-loi n° 86-033) : 50 ans après la mort, **photos 25 ans**, **folklore appartenant à l'État**,
   **pas de liberté de panorama** → prudence pour les photos de monuments récents et les expressions traditionnelles.
6. Wikidata est une **source amont et une cible aval**, jamais une dépendance en temps réel : copie locale versionnée,
   requêtes SPARQL bornées (60 s, 5 requêtes parallèles), graphe « scholarly » séparé depuis le 9 mai 2025. Pour
   contribuer en retour, les **faits structurés de rdcdata doivent être publiés en CC0**.

---

## 2. Constats détaillés

### 2.1 Religions et croyances

#### 2.1.1 Sources chiffrées

**EDS-RDC III 2023-2024 (INS, ESPK, ICF ; rapport final publié en février 2025)** — PDF FR393 téléchargé et lu
(https://dhsprogram.com/pubs/pdf/FR393/FR393.pdf) [confirmé] :

- Question **130 « Quelle est votre religion ? »**, posée aux femmes et aux hommes de 15 à 49 ans. Modalités du
  questionnaire : `01` catholique, `02` protestante, `03` Armée du Salut, `04` kimbanguiste, `05` musulmane, `06` église
  de réveil, `07` Témoins de Jéhovah, `08` animisme / religion traditionnelle, `09` sans religion, `96` autre.
- **Tableau 3.1** (répartition pondérée, femmes / hommes de 15 à 49 ans) : catholique 23,7 / 25,8 % ; protestante
  27,4 / 26,7 % ; « église non dénominationnelle » 39,1 / 33,2 % ; autre religion chrétienne 5,8 / 6,8 % ;
  animisme / religion traditionnelle 3,0 / 2,5 % ; sans religion 1,0 / 3,5 % ; autre 0,1 / 1,6 %. Effectifs pondérés
  d'environ 27 600 femmes et 11 300 hommes (somme des lignes d'âge du tableau). Le texte résume : « neuf personnes sur
  dix ont déclaré être de religion chrétienne (96 % des femmes et 93 % des hommes) ».
- **La publication regroupe les modalités** : kimbanguistes, musulmans, Armée du Salut et Témoins de Jéhovah n'y
  apparaissent pas séparément. La table de passage entre les 9 codes et les 7 catégories publiées n'a pas été trouvée
  dans les extraits lus [constat sur le texte extrait]. Seules les **microdonnées** (variable standard DHS `v130`)
  permettent de distinguer l'islam et le kimbanguisme [déduit : nomenclature DHS usuelle].
- La religion sert aussi de **variable de ventilation** dans plusieurs tableaux thématiques (lignes « Religion » dans
  d'autres chapitres) [confirmé, recherche plein texte]. **Aucun tableau religion × province** n'a été repéré dans le
  texte extrait [constat, à confirmer à la lecture des annexes]. L'échantillon est représentatif des 26 provinces
  [source secondaire, résumé du rapport des indicateurs clés PR156] : une estimation provinciale est donc possible à
  partir des microdonnées.
- Une recherche plein texte de « ethnie » et « groupe ethnique » dans le rapport ne renvoie **aucune** occurrence
  [confirmé, grep sur le texte extrait] : la variable ethnique ne semble pas publiée dans l'EDS 2023-24 (cohérent avec la
  charte du rapport 05).
- Conditions DHS : la redistribution des microdonnées est interdite (rapport 06). Les conditions de **publication de
  tabulations dérivées** (religion × province) restent à relire dans les conditions d'accès DHS [non vérifié].
- Le recensement de 1984 ne collectait **pas** la religion d'après la liste des variables du formulaire relevée dans le
  rapport 05 (§ 2.2.5) [déduit de ce rapport].

**Pew Research Center** :
- Rapport *How the Global Religious Landscape Changed From 2010 to 2020* (9 juin 2025) : 201 pays et territoires,
  plus de 2 700 sources (recensements, grandes enquêtes, registres), population de référence WPP 2024 ; jeu de données
  « Dataset of Global Religious Composition Estimates for 2010 and 2020 » et explorateur par pays
  (https://www.pewresearch.org/religion/2025/06/09/how-the-global-religious-landscape-changed-from-2010-to-2020/)
  [confirmé, lu]. Le chiffre RDC n'a pas été lu (il est dans l'explorateur).
- **Conditions d'utilisation** (https://www.pewresearch.org/about/terms-and-conditions/) [confirmé, lu] : réutilisation
  du contenu permise avec attribution (« "Report Title." Pew Research Center, Washington, D.C. (date) URL »), mais pas de
  reproduction « in principal part » ni de miroir. Les **jeux de données d'enquête** ne peuvent être publiés « in full or
  substantially in full » ; seuls des extraits sont permis, avec la clause obligatoire « Pew Research Center bears no
  responsibility for the analyses or interpretations of the data presented here ». Les traductions doivent porter un
  avertissement.
  → rdcdata peut **citer** les estimations RDC (quelques valeurs), mais pas réhéberger le fichier.

**ARDA / World Religion Database (WRD)** : ARDA héberge des données de la WRD (Brill) [source secondaire, extraits de
recherche]. La page des conditions d'ARDA a renvoyé une erreur 404 ; la licence de la WRD (abonnement commercial chez
Brill) n'a pas été lue [non vérifié]. → **ne pas intégrer** ; lien seulement.

**Autres pistes non vérifiées** : MICS RDC 2017-2018 (religion du chef de ménage ?), statistiques des missions
coloniales (annuaires des missions catholiques, rapports des sociétés missionnaires protestantes), annuaires de la
CENCO et de l'ECC. Ces séries relèvent de la **« référence historique »** (rapport 05) [déduit].

#### 2.1.2 Histoire (repères à sourcer avant publication)

| Repère | Date (EDTF) | Statut |
|---|---|---|
| Baptême de Nzinga a Nkuwu, roi du Kongo | `1491` | [source secondaire, rapport 05] |
| Mouvement antonien de Kimpa Vita (Dona Beatriz) | `1704/1706` | [déduit / non vérifié] |
| Débuts des missions protestantes (Livingstone Inland Mission, Baptist Missionary Society) | `1878~` | [déduit / non vérifié] |
| Islam dans l'Est par les réseaux commerciaux swahili-zanzibarites (Maniema, Kisangani) | `18XX` | [déduit ; voir rapport 05 § 2.1.3] |
| Prédication de Simon Kimbangu à Nkamba | `1921-04` | [source secondaire : Universalis, EBSCO, SNL] |
| Kimbangu détenu jusqu'à sa mort | `1951` | [source secondaire] |
| Reconnaissance de l'Église kimbanguiste (EJCSK) par l'administration belge | `1959` | [source secondaire, sources concordantes] |
| Entrée de l'EJCSK au Conseil œcuménique des Églises ; retrait en 2021 pour raisons doctrinales | `1969` ; `2021-06` | [source secondaire : SNL, Wikipedia] |
| Église du Christ au Congo (unification protestante) | `1970~` | [déduit / non vérifié] |
| Essor des Églises de réveil (pentecôtistes et indépendantes) | `1980~/..` | [déduit / non vérifié] |

Le nombre de fidèles kimbanguistes varie de **6 à 20 millions** selon les sources [source secondaire] : c'est un
exemple type d'assertions concurrentes à stocker dans la table `assertion` (rapport 05), sans en choisir une seule.

#### 2.1.3 Précautions

- La religion est une **DII** (« Demographically Identifiable Information ») selon les lignes directrices OCHA 2025 citées
  au rapport 05 (« such as ethnicity, gender, age, occupation, religion, or location ») [confirmé dans le rapport 05].
- Risques propres à la RDC [déduit] : accusations de sorcellerie (dont celles visant des enfants), amalgames entre islam
  et groupes armés de l'Est (ADF), rivalités entre Églises, rôle politique des confessions (CENCO, ECC) en période
  électorale.
- Conséquence : niveau de sensibilité **« modéré »** pour les répartitions nationales, **« élevé »** pour toute
  ventilation infranationale. Pas de carte en dessous de la province, toujours des intervalles de confiance, et une
  terminologie neutre (« religion traditionnelle » plutôt qu'« animisme » dans nos textes, en citant le libellé source
  tel quel).

### 2.2 Philosophie et pensée

#### 2.2.1 Le débat fondateur

- **Placide Tempels**, missionnaire franciscain belge, *La philosophie bantoue* : première édition en français en **1945
  à Élisabethville** (Lubumbashi), édition Présence africaine de **1949**, citée le plus souvent. La même année,
  *Présence africaine* n° 7 publie des « Témoignages sur La Philosophie bantoue du Père Tempels » [source secondaire :
  core.ac.uk, Univ. Paris 1 (extrait de Hountondji)].
- **Critique** : Paulin Hountondji (**béninois**), *Sur la « philosophie africaine » : critique de l'ethnophilosophie*
  (1977), qualifie l'ouvrage d'« ethnophilosophie » et analyse aussi « le Rwandais Kagamé » [source secondaire,
  extraits]. **Alexis Kagame est bien rwandais** (*La philosophie bantu-rwandaise de l'être*, 1956) [confirmé par la
  source citée pour la nationalité ; date de l'ouvrage : déduit / non vérifié]. Fabien Eboussi Boulaga (camerounais) est
  un autre critique majeur [déduit / non vérifié].
- **Règle de modélisation** : la nationalité se stocke par **assertion sourcée** et non par déduction. Le piège
  Kagame (rwandais) vaut aussi pour la littérature : Sony Labou Tansi, Tchicaya U Tam'si, Alain Mabanckou et Emmanuel
  Dongala sont du **Congo-Brazzaville** [déduit / non vérifié, à sourcer] ; la Sape et le FESPAM ont aussi une forte
  composante brazzavilloise.

#### 2.2.2 Penseurs congolais (liste de départ, à valider par des spécialistes)

| Penseur | Éléments trouvés | Statut |
|---|---|---|
| Tshiamalenga Ntumba | Né le 1er novembre 1932 à Mbuji-Mayi, décédé le 16 mai 2020 ; théologien et philosophe ; théorie de la **« bisoïté »** ; 3 livres et 69 articles ; journée d'hommage à l'UNIKIN (ACP, 2023) | [source secondaire : acp.cd] |
| Okolo Okonda (Okolo Okonda w'Oleko) | *Pour une philosophie de la culture et du développement. Recherches d'herméneutique et de praxis africaines* (Presses universitaires du Zaïre, **1986**) ; doctorat à Lubumbashi (1976 ou 1979 selon les sources), séjour à Heidelberg auprès de Gadamer ; *Hegel et l'Afrique* (2010) | [source secondaire : revue *Nokoko* 6, Carleton] |
| V. Y. Mudimbe | *The Invention of Africa* (1988), *L'odeur du père* (1982) ; né en 1941 (Jadotville / Likasi) | [déduit / non vérifié] |
| P. Ngoma-Binda | Présenté comme représentant actuel de « l'école philosophique de Kinshasa » | [source secondaire : revue *Quest*] |
| Elungu Pene Elungu, Kinyongo Jeki, Nkombe Oleko, Mabika Kalanda (*La remise en question*, 1967), Kä Mana, Ernest Wamba dia Wamba, Vincent Mulago, Tharcisse Tshibangu (débat de 1960 sur la « théologie africaine » avec A. Vanneste), *Des prêtres noirs s'interrogent* (1956) | Pistes à vérifier | [déduit / non vérifié] |

**Couverture de Wikidata** — une seule requête SPARQL de comptage, exécutée le 2026-12-28 (personnes avec
`P27` citoyenneté = `Q974`, dont le libellé français renvoyé est « République démocratique du Congo », par `P106`
occupation) [confirmé par exécution] :

| Occupation (QID) | Nombre |
|---|---|
| écrivain (Q36180) | 1 193 |
| footballeur (Q937857) | 790 |
| chanteur (Q177220) | 200 |
| musicien (Q639669) | 119 |
| artiste peintre (Q1028181) | 66 |
| réalisateur de cinéma (Q2526255) | 44 |
| **philosophe (Q4964182)** | **32** |

Limites : les personnes rattachées seulement au « Congo belge » ou au « Zaïre » comme citoyenneté ne sont pas comptées.
On voit pourtant un **déficit net pour la pensée et les arts plastiques**, donc une occasion de contribution (§ 3).

#### 2.2.3 Sources bibliographiques

| Source | Conditions | Statut |
|---|---|---|
| **Wikidata** | Données structurées en CC0 ; dumps JSON hebdomadaires et dumps incrémentaux quotidiens (https://www.wikidata.org/wiki/Wikidata:Database_download) | [confirmé] |
| **Graphe « scholarly » de Wikidata** | Depuis le **9 mai 2025**, les articles scientifiques (P31 = Q13442814, ou P13046) sont **hors** de query.wikidata.org, sur **query-scholarly.wikidata.org** ; requêtes croisées par fédération ; pas de fusion prévue (https://www.wikidata.org/wiki/Wikidata:SPARQL_query_service/WDQS_graph_split) | [confirmé] |
| **data.bnf.fr** | « Licence ouverte de l'État », réutilisation libre « y compris commercial », attribution nécessaire ; SPARQL et dumps (https://data.bnf.fr/fr/about) | [confirmé] |
| **OpenAlex** | Données en CC0, snapshot gratuit ; **clé d'API obligatoire depuis février 2026**, tarification à l'usage avec un quota gratuit quotidien (https://help.openalex.org/access/pricing/ ; https://developers.openalex.org/api-reference/authentication) | [source secondaire : extraits, pages non lues en entier] |
| IdRef / SUDOC, VIAF | Licences supposées ouvertes (Licence ouverte, ODC-By) | [non vérifié] |
| WorldCat (OCLC) | API réservée aux abonnés ; conditions restrictives supposées | [non vérifié] → lien seulement |
| Google Scholar | Exclu (pas d'API, conditions incompatibles), conformément à la mission | — |

### 2.3 Arts, musées et patrimoine

#### 2.3.1 Collections muséales

| Institution | Métadonnées | Images | Accès machine | Statut |
|---|---|---|---|---|
| **Metropolitan Museum (New York)** | **CC0** (« waived all copyright… unrestricted commercial and noncommercial use »), plus de 470 000 œuvres, CSV sur GitHub | **CC0 pour les œuvres du domaine public** (champ `isPublicDomain`) ; images servies par l'API | API sans clé, **80 requêtes/s max** ; `/search` déprécié et retiré le 1er octobre 2026 → `/v1.1/search` paginé (500 max par page, 10 000 en tout) (https://metmuseum.github.io/ ; https://github.com/metmuseum/openaccess) | [confirmé] |
| **Smithsonian Open Access** | Dépôt sous **CC0-1.0**, plus de 11 millions de notices JSON par unité ; bucket AWS (Registry of Open Data) ; schéma EDAN (https://github.com/Smithsonian/OpenAccess) | CC0 seulement pour les objets marqués CC0 ; le mécanisme de marquage n'est pas décrit dans le README | API api.si.edu (clé api.data.gov) | [confirmé pour le dépôt ; si.edu/openaccess a renvoyé une erreur 403 ; API : non vérifié] |
| **Europeana** | **CC0** pour toutes les métadonnées (Data Exchange Agreement, 2011) | Selon la déclaration de droits de chaque objet ; filtre `reusability=open` | Search API `https://api.europeana.eu/record/v2/search.json`, **clé gratuite** liée à un compte, une clé par application, non partageable | [source secondaire pour le CC0 et la clé ; doc Search API lue partiellement : confirmé] |
| **AfricaMuseum (MRAC, Tervuren)** | **CC BY-NC-SA 2.0 BE** ; usage « private, educational or scientific » seulement ; commercial sur accord écrit du directeur général (https://www.africamuseum.be/en/legal/data_policy) | Idem | Aucune API ni base en ligne mentionnée sur la page | [confirmé] |
| **British Museum** | Une partie des contenus sous **CC BY-NC-SA 4.0** ; « © Trustees of the British Museum » ; usage non commercial gratuit, commercial sous licence | Idem | Pas d'API vérifiée | [source secondaire ; pages officielles en 403] |
| **Musée du quai Branly – Jacques Chirac** | Catalogue en ligne gratuit « à des fins strictement culturelles, informatives ou de recherche » ; mentions légales très restrictives ; la Licence ouverte s'applique au répertoire du ministère, pas aux images | Réservées | Aucune API trouvée | [source secondaire] |
| **Musée national de la RDC (MNRDC, Kinshasa)** | Inauguré en **novembre 2019** (bâtiment financé par la Corée, remis en juin 2019), environ 12 000 objets, géré par l'**IMNC** | — | **Aucun catalogue en ligne trouvé** | [source secondaire : *Modern Africa*, 2020] |

#### 2.3.2 Restitutions

- **Rapport Sarr-Savoy** (novembre 2018, commandé par la présidence française) [déduit / non vérifié : non relu].
- **Belgique** : loi adoptée le **30 juin 2022** « reconnaissant le caractère aliénable des biens liés au passé colonial de
  l'État belge… ». Elle couvre les biens mobiles de l'État fédéral dans les musées fédéraux, acquis entre l'Acte de Berlin
  (**26/02/1885**) et l'indépendance. **Restes humains et archives exclus.** La restitution exige un **traité bilatéral**
  et un **examen scientifique** par une commission mixte. Un projet de traité a été transmis à la RDC ; les décisions
  seront publiées en ligne (https://www.africamuseum.be/en/about_us/restitution, mise à jour du 23/01/2023) [confirmé].
  La date du 3 juillet 2022 citée dans la mission est probablement celle de la promulgation ; la date de publication au
  *Moniteur belge* n'a pas été lue [non vérifié].
- Suites : recherche de provenance conjointe RDC–Belgique (réunions à Kinshasa en décembre 2025, forum « PROCHE » à
  Tervuren en février 2026, recommandation que la RDC se dote de sa propre loi), revendication congolaise sur environ 500
  restes humains (2026) [source secondaire : africamuseum.be (agenda), Brussels Times, AllAfrica]. Aucun traité signé n'a
  été trouvé [non vérifié].
- **France** : loi-cadre sur la restitution des biens culturels appropriés illicitement entre 1815 et le **23 avril 1972**,
  adoptée définitivement à l'unanimité le **7 mai 2026**, avec une commission nationale et une décision par décret en
  Conseil d'État (https://www.culture.gouv.fr/presse/communiques-de-presse/adoption-definitive-de-la-loi-relative-a-la-restitution-de-biens-culturels)
  [source secondaire : extrait ; promulgation au JO non vérifiée ; borne de début divergente selon la presse].
- **Pour rdcdata** : la provenance et le statut de restitution sont des **attributs datés** d'un artefact (assertions
  sourcées), et un **suivi public des restitutions** est un contenu phare possible (§ 3.4).

#### 2.3.3 Patrimoine UNESCO

- **Patrimoine mondial (5 biens naturels)** : Virunga (1979), Garamba (1980), Kahuzi-Biega (1980), **Salonga (1984)**,
  Réserve de faune à okapis (1996) [Salonga : source secondaire ; autres années : déduit / non vérifié ; la page UNESCO
  du pays a renvoyé une erreur 403]. Statut « en péril » : **Virunga maintenu en 2025** (décision 47 COM 7A.12),
  **Kahuzi-Biega maintenu en 2026** (48 COM 7A.49) ; une page UNESCO évoque **4 biens en péril** [source secondaire :
  extraits de décisions]. → Le statut « en péril » est une **série annuelle** à stocker avec la référence de la décision.
- **Patrimoine immatériel** : **rumba congolaise**, élément n° **01711**, candidature **conjointe RDC et République du
  Congo**, inscrite en décembre 2021 sur la Liste représentative (décision **16.COM 8.B.8**)
  (https://ich.unesco.org/en/decisions/16.COM/8.B.8 ; https://ich.unesco.org/en/RL/congolese-rumba-01711) [source
  secondaire : extraits des pages UNESCO].
- **Données de l'UNESCO** : flux XML, RSS, KML, XLS du Centre du patrimoine mondial. Les FAQ exigent une **autorisation
  écrite préalable** pour toute republication et une licence (payante) pour la syndication ; l'accès est gratuit pour un
  usage personnel non commercial (https://whc.unesco.org/en/faq/126 ; /en/faq/125) [source secondaire : extraits ; le site
  renvoie un défi anti-robot]. → **Ne pas aspirer les données de l'UNESCO** : rdcdata enregistre des **faits** (nom,
  année, critères, statut) depuis Wikidata (CC0, propriété `P757` identifiant du patrimoine mondial [déduit]) et renvoie
  vers la page de l'UNESCO.

#### 2.3.4 Arts plastiques (pistes)

Arts « classiques » (Kongo, Luba, Kuba, Songye, Chokwe, Lega, Mangbetu…), modernes (atelier du Hangar à Élisabethville
fondé par Pierre Romain-Desfossés vers 1946, Académie des beaux-arts de Kinshasa), peinture populaire (Chéri Samba,
Moke, Tshibumba Kanda Matulu), contemporains (Bodys Isek Kingelez, Sammy Baloji, Freddy Tsimba) [déduit / non vérifié].
Les attributions ethniques des musées (« Luba », « Songye ») sont des **catégories de catalogage**, souvent coloniales :
on les présente comme « style attribué par l'institution X », sans les projeter sur une population (charte 05, points 2
et 3).

### 2.4 Musique

#### 2.4.1 Repères (rumba, soukous, ndombolo)

Premiers labels de Léopoldville (Ngoma, Opika, Loningisa), Wendo Kolosoy (« Marie-Louise »), Grand Kallé et l'African
Jazz (« Indépendance Cha Cha », 1960), Franco et l'OK Jazz (1956), Tabu Ley Rochereau, Zaïko Langa Langa (1969), Papa
Wemba, soukous, puis ndombolo (années 1990 : Wenge Musica, Koffi Olomide, JB Mpiana, Werrason), Fally Ipupa ; inscription
UNESCO en 2021 [déduit / non vérifié, sauf UNESCO : source secondaire]. L'UNESCO rattache la rumba à une danse ancienne
appelée *nkumba* (« nombril » / « taille » en kikongo) [source secondaire].

#### 2.4.2 Bases ouvertes

| Source | Licence | Remarques | Statut |
|---|---|---|---|
| **MusicBrainz** | **Core en CC0** : artistes, enregistrements, œuvres, sorties, groupes de sorties, labels, lieux, événements, instruments, genres, séries, aires, relations et URL. **Supplementary en CC BY-NC-SA 3.0** : annotations, tags (y compris les associations de genres), notes, statistiques, index, historique. Live Data Feed : NC-SA. Snapshot complet **2 fois par semaine**, découpé par licence (https://musicbrainz.org/doc/About/Data_License ; https://musicbrainz.org/doc/MusicBrainz_Database) | **Attention : les tags de genre sont NC** → les genres viennent de Wikidata | [confirmé] |
| **Discogs** | Dumps mensuels (releases, artistes, labels, masters) en XML, **CC0** (https://data.discogs.com/) ; images non couvertes | Riche pour les 33 et 45 tours congolais | [confirmé] |
| **Wikidata** | CC0 ; propriétés d'identifiants MusicBrainz et Discogs (`P434`, `P1953`) | Pivot d'alignement | [CC0 : confirmé ; numéros de propriétés : déduit] |
| Cover Art Archive | Hors du dataset MusicBrainz | Pochettes sous droits → lien | [confirmé] |

#### 2.4.3 Archives sonores

- **ILAM** (International Library of African Music, Rhodes University, fondée par Hugh Tracey en 1954) : plus de
  12 000 à 14 000 items en ligne ; enregistrements de terrain au Congo belge en **1952** (Kasaï, Katanga, nord du pays) ;
  ILAM est le détenteur des droits ; une partie est diffusée par Smithsonian Folkways [source secondaire]. Licence de
  réutilisation : **non trouvée**.
- **Smithsonian Folkways** : catalogue commercial ; l'Open Access CC0 du Smithsonian ne couvre pas les enregistrements
  Folkways [déduit / non vérifié].
- **AfricaMuseum** : archives d'ethnomusicologie, régime NC-SA ou autorisation (§ 2.3.1) [déduit de la politique générale].
- **Internet Archive (Great 78 Project)** : procès des majors (UMG, Sony…) portant sur 4 142 enregistrements, réglé par
  une **transaction confidentielle** en septembre 2025 ; des milliers d'enregistrements ont été retirés [source
  secondaire]. → Ne pas considérer les 78 tours numérisés comme libres de droits.
- **Droits** : en RDC, la protection dure 50 ans après la mort de l'auteur (art. 74 de l'Ordonnance-loi 86-033). Les
  enregistrements congolais des années 1950 restent souvent protégés (auteurs morts après 1976), et les droits voisins
  s'y ajoutent [déduit à partir de § 2.8]. **rdcdata ne publie que des métadonnées et des liens** vers des écoutes
  licites (sites des archives, plateformes officielles).

### 2.5 Cuisine et alimentation

- **Plats** (à documenter et sourcer) : pondu / sakasaka (feuilles de manioc), fufu (manioc, maïs), chikwangue
  (kwanga), liboke (cuisson en papillote de feuilles), moambe (sauce à la noix de palme, partagée avec le Congo et le
  Gabon), makayabu (poisson salé), mbinzo (chenilles), madesu (haricots), ngai-ngai (oseille), bugali / ugali dans l'Est
  [déduit / non vérifié].
- **Tables de composition** :
  - **Table du bassin du Congo** (CIFOR-ICRAF et Université de Yaoundé I, **juin 2023**) : Cameroun, RCA, **RDC**, Guinée
    équatoriale, Gabon, Congo ; le guide note que seuls le Cameroun et la RDC avaient eu des tables auparavant (guide :
    https://www.cifor-icraf.org/publications/pdf_files/Books/FCT-Guide-EN.pdf, **erreur 403**, connu par extrait)
    [source secondaire]. Licence non lue.
  - **Degroote (1966)**, *Tables de composition alimentaire pour la République démocratique du Congo* (ONRD Kinshasa),
    listée par INFOODS [source secondaire] → « référence historique ».
  - **WAFCT 2019** (FAO/INFOODS, Afrique de l'Ouest) : **ne couvre pas la RDC** (Bénin, Burkina Faso, Gambie, Ghana,
    Guinée, Mali, Niger, Nigeria, Sénégal) ; utile seulement pour des aliments communs (manioc, palme…) en signalant
    l'origine [source secondaire, page FAO].
  - Réseau **CAFOODS** (Afrique centrale) [source secondaire].
- **FAOSTAT** (bilans alimentaires, production) : CC BY 4.0 (rapport 03), niveau pays.
- **Méthode pour un contenu fiable** : chaque plat est une entité (`type = plat`) avec des **ingrédients** (entités
  `aliment` reliées aux codes FAOSTAT et aux lignes des tables de composition), des **aires d'usage** sourcées (provinces,
  attestées par des sources ethnographiques ou des enquêtes, jamais déduites de l'ethnie), des **noms vernaculaires** par
  langue (`ln`, `sw-CD`, `ktu`, `lua`…) et un **statut éditorial**. Les recettes sont des textes rédigés par rdcdata ou
  des contributeurs nommés (CC BY 4.0), avec relecture. Aucune allégation nutritionnelle ou de santé sans source.

### 2.6 Littérature, cinéma, mode, sport, médias

- **Littérature** : Wikidata compte **1 193 écrivains** de citoyenneté RDC (§ 2.2.2). Pistes : Paul Lomami Tshibamba
  (*Ngando*, 1948), V. Y. Mudimbe, Zamenga Batukezanga, Pius Ngandu Nkashama, Clémentine Faïk-Nzuji, In Koli Jean
  Bofane, Fiston Mwanza Mujila, Sinzo Aanza [déduit / non vérifié]. Il faut séparer les auteurs du Congo-Brazzaville.
  Sources : BnF (Licence ouverte), Wikidata, OpenAlex pour les travaux universitaires.
- **Cinéma** : *La vie est belle* (1987, Mweze Ngangura et Benoît Lamy, avec Papa Wemba), *Viva Riva!* (Djo Munga, 2010),
  documentaires de Dieudo Hamadi ; *Félicité* (2017) est un film d'Alain Gomis (franco-sénégalais) tourné à Kinshasa
  [déduit / non vérifié]. Le rôle (réalisateur, pays de production, lieu de tournage) se modélise par des relations
  distinctes.
- **Mode — la Sape** (Société des ambianceurs et des personnes élégantes) : phénomène partagé entre Brazzaville et
  Kinshasa, associé à Papa Wemba [déduit / non vérifié] → entité `tradition` à deux pays.
- **Sport** [source secondaire, sources concordantes : Wikipedia, CAF, FIFA] :
  - **Léopards** : Coupe d'Afrique des nations **1968 et 1974** (la seconde sous le nom de Zaïre) ; **Coupe du monde
    1974**, première participation.
  - **TP Mazembe** : Ligue des champions africaine **1967, 1968, 2009, 2010, 2015** (le total varie selon les sources) ;
    **première équipe africaine finaliste de la Coupe du monde des clubs** (2010, défaite 3-0 contre l'Inter).
  - **AS Vita Club** (champion d'Afrique 1973) et le **« Rumble in the Jungle »** (Ali–Foreman, Kinshasa, 30 octobre
    1974), Dikembe Mutombo (NBA) [déduit / non vérifié].
  - **Olympedia** : pied de page « © OlyMADMen 2006 — 2026 », **aucune licence** (https://www.olympedia.org/static/about)
    [confirmé] → pas de réutilisation ; les données FIFA ont des conditions non lues [non vérifié] → Wikidata et sources
    primaires (rapports de la CAF), avec lien.
- **Médias** : Radio Okapi, RTNC, presse kinoise ; données d'audience et classements de la liberté de la presse (RSF) à
  licences non vérifiées [non vérifié]. Les médias sont des entités `organisation`, utiles aussi comme **sources**.

### 2.7 Histoire des peuples : migrations, origines, royaumes, langues (complément du rapport 05)

- **Cadre** : le rapport 05 couvre l'expansion bantoue (Seidensticker 2021, Koile 2022), les royaumes (Kongo, Luba,
  Lunda, Kuba), Glottolog (CC BY 4.0), les cartes ethnographiques et la **charte éthique** (aucun décompte ethnique,
  patrimoine et géographie seulement, endonymes d'abord). On ne le répète pas ici.
- **D-PLACE — licence exacte (contradiction 03 / 05 résolue)** [confirmé] :
  - `github.com/D-PLACE/dplace-data` (ancien dépôt) : **CC-BY-4.0** (c'est ce qu'a lu le rapport 05) ;
  - `github.com/D-PLACE/dplace-cldf` (dépôt **actuel**, qui agrège 14 jeux D-PLACE, 29 phylogénies Phlorest et Glottolog) :
    « This dataset is licensed under a **CC-BY-NC-4.0** license » (c'est ce qu'a retenu le rapport 03) ;
  - **Ethnographic Atlas v3.2.1** (Zenodo 10.5281/zenodo.17602181, **13 novembre 2025**) : **CC BY-NC 4.0**.
  → Les versions actuelles sont **non commerciales**. Une version ancienne sous CC BY reste réutilisable sous cette
  licence (une licence CC n'est pas révocable [déduit]), mais elle est moins à jour et les noms péjoratifs y sont moins
  corrigés : **classer D-PLACE en « non commerciale »** et l'isoler (rapport 06).
- **Peuples autochtones pygmées** : Batwa / Twa (Kivu, Tanganyika, Équateur…), Mbuti, Efe et Asua (Ituri), et d'autres
  groupes ; la présence des Aka (surtout RCA et Congo) en RDC est à vérifier [déduit / non vérifié].
  **Loi n° 22/030 du 15 juillet 2022 portant protection et promotion des droits des peuples autochtones pygmées** :
  adoptée par l'Assemblée nationale le 7 avril 2022 puis par le Sénat (juin 2022), promulguée en novembre 2022 (le 14 ou
  le 16 selon les sources), publiée au *Journal officiel* (numéro spécial) ; elle définit ces peuples comme des
  chasseurs-cueilleurs (art. 2) ; un arrêté ministériel de 2025 crée un cadre de concertation
  (https://faolex.fao.org/docs/pdf/cng213451.pdf, non ouvert ; HRW, Greenpeace, ACP, LEAP/UNEP) [source secondaire].
  Cela **répond à la question ouverte 10 du rapport 05** (référence de la loi), sous réserve de lecture du JO.
  → Les principes **CARE** s'appliquent (charte 05, point 9) : consultation des organisations représentatives avant de
  publier des contenus culturels les concernant (musique, savoirs forestiers, photos).
- **Royaumes et chefferies comme patrimoine** : on reprend la table `entite_politique` du rapport 05 (Kongo, Luba, Lunda,
  Kuba, puis Kazembe, Yeke/Msiri, Tio, Zande, Mangbetu…). Le graphe « connaissance » y ajoute les **titres** (mani
  Kongo, mulopwe, nyim), les **regalia et objets** (artefacts de musées), les **traditions** (bwami lega, mukanda
  [déduit]) et les **lieux** (capitales historiques), toujours sans dimension démographique.
- **Archéologie** [source secondaire : Nikis 2021, AfricaMuseum ; de Maret, *Journal of African History*] :
  - **Dépression de l'Upemba** : séquence Kamilambien → Kisalien ancien → **Kisalien classique** (bornes divergentes :
    IXe–XIIe s. ou XIe–XIVe s.) → **Kabambien** (à partir du XIVe s. environ) ; **Sanga** fouillé en 1957-1958 et relancé
    en 1988 ; tombes kisaliennes parmi les plus riches d'Afrique centrale.
  - **Katoto** (fouillé en 1959), seul site fouillé de la culture **katotienne** (IXe–XIIIe s.), au sud de la dépression.
  - **Croisettes** de cuivre (lingots et monnaie) trouvées dans les tombes.
  - Bornes divergentes → table `assertion` et dates EDTF (`08XX/12XX`, `~`).
  - **Os d'Ishango** (§ 2.8.1).

### 2.8 Sciences et technologie

#### 2.8.1 Savoirs techniques anciens

- **Os d'Ishango** : découvert en **1950** par le géologue belge Jean de Heinzelin (Institut royal des sciences
  naturelles de Belgique) au bord du lac Édouard, près de la Semliki. Daté d'**environ 20 000 ans** d'après la page du
  musée, après des estimations anciennes divergentes (9 000–6 500 av. J.-C., jusqu'à 44 000 ans). Exposé à Bruxelles
  (https://www.naturalsciences.be/en/museum/exhibitions-activities/250-years-of-natural-sciences/the-ishango-bone)
  [source secondaire : extrait de la page de l'IRSNB]. Son interprétation mathématique est **débattue** et doit être
  présentée comme telle [déduit].
- **Métallurgie** : cuivre du Katanga (croisettes, § 2.7), métallurgie du fer liée aux expansions bantoues (rapport 05),
  forge et pouvoir (figures de rois forgerons) [déduit / non vérifié, à sourcer avec l'archéologie].
- Autres savoirs : textiles en raphia kuba, pharmacopée, architecture, navigation fluviale, numération et mémoire (lukasa
  luba) [déduit / non vérifié]. **Savoirs traditionnels** = sujet CARE et droit du folklore (§ 2.9).

#### 2.8.2 Sciences et institutions modernes

- **TRICO I** (Kinshasa, Lovanium) : réacteur TRIGA Mark I de **50 kW**, **premier réacteur nucléaire d'Afrique**,
  premier état critique le **6 juin 1959**, arrêté le 29 juin 1970 ; **TRICO II** (TRIGA Mark II de 1 MW), état
  critique le **24 mars 1972**, **à l'arrêt depuis 2003 ou 2004** ; revue de l'AIEA en mai 2018 ; centre devenu
  **CREN-K** [source secondaire : World Nuclear News, Wikipedia ; état actuel en 2026 non vérifié].
- **INRB et Jean-Jacques Muyembe-Tamfum** : envoyé à **Yambuku en 1976** comme jeune professeur de microbiologie de
  l'Université de Kinshasa ; **mAb114** isolé d'un survivant de **Kikwit (1995)** et développé avec le Vaccine Research
  Center du NIAID ; commercialisé sous le nom d'**Ebanga** (Ridgeback), **approuvé par la FDA le 21 décembre 2020** (communiqué
  du 22), deuxième traitement approuvé contre Ebola après Inmazeb, après l'essai PALM en RDC [source secondaire :
  Business Wire, NIH/Frederick, Antibody Society ; le rôle exact de Muyembe à chaque étape varie selon les sources →
  assertions sourcées].
- Universités (Lovanium 1954, Université officielle du Congo à Élisabethville 1956, puis UNIKIN, UNILU, UNIKIS…) et
  instituts (INERA / ex-INEAC à Yangambi, CRSN Lwiro / ex-IRSAC, Observatoire volcanologique de Goma, CGEA/CREN-K)
  [déduit / non vérifié].
- **Sources ouvertes pour la science congolaise** : OpenAlex (CC0, publications par institution et pays d'affiliation),
  ROR pour le registre des institutions (CC0 [déduit / non vérifié]), UIS UNESCO pour les statistiques de R&D
  (CC BY-SA 4.0, rapport 03), Wikidata.

#### 2.8.3 Innovation et numérique actuels

- **Robots de circulation de Kinshasa** : conçus par l'ingénieure **Thérèse Izay Kirongozi** et la coopérative
  **Women's Technologies (Wotech)** ; premiers robots en **2013**, cinq à Kinshasa et un à Lubumbashi en 2015 (remise à la
  police le 4 mars 2015) ; accueil mitigé (le gouverneur jugeait qu'ils ne remplaçaient pas des policiers) [source
  secondaire : Al Jazeera 2014, Quartz, Wikipedia].
- **Télécoms et mobile money** : l'**ARPTC** publie des observatoires trimestriels. D'après la presse, au T4 2025 :
  73,9 millions d'abonnements mobiles actifs (pénétration de 65,9 %), 34,3 millions d'abonnements actifs au mobile money
  (30,6 %) ; au T2 2026, environ 39 millions d'abonnements à l'internet mobile [source secondaire : CIO Mag, ACP, relais
  LinkedIn ; rapport ARPTC original non lu]. Ce sont des **statistiques** à mettre dans une base thématique (numérique),
  le graphe ne gardant que les **entités** (opérateurs, services, innovations).
- **Start-ups** : rapports d'investissement (Partech, Briter Bridges…) aux licences propriétaires [non vérifié] → entités
  `organisation` sourcées, sans reprise des bases.

### 2.9 Droit d'auteur congolais et règles de Wikimedia Commons

- **Ordonnance-loi n° 86-033 du 5 avril 1986** (protection du droit d'auteur et des droits voisins), d'après la page
  Commons sur la RDC (https://commons.wikimedia.org/wiki/Commons:Copyright_rules_by_territory/Democratic_Republic_of_the_Congo)
  [source secondaire fiable, à confirmer sur WIPO Lex] :
  - durée : **50 ans après la mort** (art. 74) ; œuvres anonymes : 50 ans après publication (art. 76) ;
    **photographies : 25 ans après la première publication** (art. 77) ;
  - **folklore : le droit appartient à l'État** (art. 14) ; une œuvre inspirée du folklore appartient à son créateur
    (art. 15) ;
  - **pas de liberté de panorama** exploitable (art. 28 : seulement la presse imprimée traditionnelle) ;
  - **actes officiels** non protégés (art. 7) ; les autres publications publiques le sont ;
  - Berne : 1960 ou 1963 ; restauration URAA au 1er janvier 1996.
- **Commons** n'accepte **ni NC ni ND** ; une œuvre doit être libre aux **États-Unis et dans le pays d'origine** ;
  exception pour les reproductions fidèles d'œuvres 2D du domaine public
  (https://commons.wikimedia.org/wiki/Commons:Licensing) [confirmé].
- **RightsStatements.org** : 12 déclarations normalisées (InC, InC-EDU, InC-NC, InC-RUU, InC-OW-EU, NoC-CR, NoC-NC,
  NoC-OKLR, NoC-US, CNE, UND, NKC), URI `http://rightsstatements.org/vocab/{CODE}/1.0/`
  (https://rightsstatements.org/page/1.0/) [confirmé] → vocabulaire de droits des médias, à côté des identifiants SPDX.

### 2.10 Wikidata et Wikimedia : conditions techniques

- **WDQS** (https://www.mediawiki.org/wiki/Wikidata_Query_Service/User_Manual) [confirmé] : délai **60 s** par requête ;
  **60 s de calcul par minute** par client (user-agent + IP) ; **30 requêtes en erreur par minute** ; **5 requêtes
  parallèles par IP** ; HTTP 429 avec `Retry-After` ; ban temporaire en cas d'insistance ; User-Agent conforme exigé. Le
  service v1 décrit est garanti **jusqu'en juin 2027** ; un service v2 existe.
- **User-Agent** (https://foundation.wikimedia.org/wiki/Policy:Wikimedia_Foundation_User-Agent_Policy) [confirmé] :
  `<client>/<version> (<contact>) <bibliothèque>/<version>` ; un user-agent générique ou vide → **HTTP 403** ; imiter un
  navigateur est considéré comme malveillant.
- **Dumps** : JSON (recommandé) hebdomadaire ; RDF « all » et « truthy » ; lexèmes ; **incrémentaux quotidiens**
  (`dumps.wikimedia.org/other/incr/wikidatawiki/`) ; 130,53 Gio compressés pour la copie de janvier 2024 ; CC0 pour les
  espaces de noms structurés (https://www.wikidata.org/wiki/Wikidata:Database_download) [confirmé].
- **Bots** : politique formelle avec processus d'approbation et exigences (https://www.wikidata.org/wiki/Wikidata:Bots)
  [confirmé pour l'existence ; détail des exigences non lu].
- **Communauté locale** : **Wikimedians of Democratic Republic of Congo User Group (WMDRC-UG)**, approuvé en novembre
  2018, plus de 100 bénévoles, activités Wiki Loves Africa, Wiki Loves Monuments 2025 en RDC, WikiForHumanRights 2025
  (https://meta.wikimedia.org/wiki/WMDRC-UG) [source secondaire]. Le groupe **WikiLinguila** travaille sur les langues
  (lingala, tshiluba…) [source secondaire].

---

## 3. Recommandations pour rdcdata.org

### 3.1 Livrable (a) — Catalogue des sources culturelles (licence et priorité)

Classes de licence du rapport 06 : `open`, `share_alike`, `non_commercial`, `contractual`, `unknown`.
Priorités : **MVP** (T1 2027), **P2** (2027), **P3** (plus tard). Mode : **I** = intégration des données ; **L** = lien
seulement ; **M** = médias hébergés.

| # | Source | Domaine | Licence | Classe | Mode | Priorité |
|---|---|---|---|---|---|---|
| 1 | Wikidata (dumps et SPARQL) | Tous | CC0 | open | I | **MVP** |
| 2 | Glottolog 5.4 | Langues | CC BY 4.0 | open | I | **MVP** (rapport 05) |
| 3 | EDS-RDC III 2023-24 (rapport publié) | Religion | Rapport public, microdonnées DHS sous conditions | contractual | I (tableaux publiés) | **MVP** |
| 4 | Wikimedia Commons (fichiers CC0 / PD) | Images | CC0, PD | open | M | **MVP** |
| 5 | Metropolitan Museum Open Access | Arts | CC0 (métadonnées et images PD) | open | I + M | P2 |
| 6 | Smithsonian Open Access | Arts, sciences | CC0 (objets marqués) | open | I + M | P2 |
| 7 | Europeana | Arts, archives | Métadonnées CC0 ; médias selon droits | open / variable | I (métadonnées) + L | P2 |
| 8 | MusicBrainz (core uniquement) | Musique | CC0 | open | I | P2 |
| 9 | Discogs dumps | Musique | CC0 | open | I | P2 |
| 10 | data.bnf.fr | Bibliographie | Licence ouverte (attribution) | open | I | P2 |
| 11 | OpenAlex | Sciences, pensée | CC0 (clé d'API) | open | I | P2 |
| 12 | FAOSTAT | Alimentation | CC BY 4.0 | open | I | P2 (rapport 03) |
| 13 | Table de composition du bassin du Congo (2023) | Alimentation | À vérifier | unknown | L puis I | P2 |
| 14 | Pew Research (estimations 2010-2020) | Religion | Conditions Pew : extraits, attribution, avertissement | contractual | I (quelques valeurs citées) | P2 |
| 15 | UNESCO patrimoine mondial et immatériel | Patrimoine | Autorisation requise | contractual | L (faits via Wikidata) | **MVP** (carte) |
| 16 | AfricaMuseum (collections, archives, monographies) | Arts, histoire | CC BY-NC-SA 2.0 BE / sans licence | non_commercial | L | P2 |
| 17 | British Museum | Arts | CC BY-NC-SA 4.0 (partiel) | non_commercial | L | P3 |
| 18 | Quai Branly | Arts | Réservé | contractual | L | P3 |
| 19 | D-PLACE (CLDF, EA v3.2.1) | Ethnographie | CC BY-NC 4.0 | non_commercial | I isolé ou L | P3 |
| 20 | MusicBrainz supplementary, Live Data Feed | Musique | CC BY-NC-SA 3.0 | non_commercial | Exclu | — |
| 21 | ILAM, Smithsonian Folkways, Internet Archive 78 | Sons | Sous droits / non précisé | contractual / unknown | L | P2 |
| 22 | ARDA / World Religion Database | Religion | Non lue / abonnement | unknown | L | P3 |
| 23 | Olympedia, FIFA | Sport | Aucune licence / non lue | unknown | L | P3 |
| 24 | ARPTC (observatoires) | Numérique | Non lue | unknown | Statistiques → base thématique | P2 |
| 25 | IMNC / MNRDC, ISP, universités congolaises | Patrimoine | Partenariat à négocier | contractual | Convention | P2 |
| 26 | Degroote 1966, annuaires missionnaires | Alimentation, religion | Domaine public ? (à vérifier) | unknown | Référence historique | P3 |

### 3.2 Livrable (b) — Modèle de données « connaissance »

**R1. Une base D1 dédiée `rdcdata-connaissance`**, distincte de `rdcdata-histoire` (rapport 05) et des bases
statistiques. *Justification* : principe « une base par thème » et absence de jointure entre bases D1 (rapport 02) ;
volume faible (environ 100 000 entités × quelques Ko, bien moins que la limite de 10 Go) [déduit]. Un **Wikibase
autohébergé** est écarté : il demande MediaWiki, MySQL et un moteur SPARQL, incompatibles avec une pile 100 % Cloudflare
[déduit].

**R2. Identifiants** : `k_<type>_<slug>` stables (ex. `k_pers_tshiamalenga_ntumba`, `k_plat_liboke`), URI publique
`https://rdcdata.org/k/<id>`. Le QID Wikidata est un **alignement**, pas la clé primaire : rdcdata doit pouvoir décrire
des entités absentes de Wikidata. Les entités historiques déjà définies dans `rdcdata-histoire` (`per_…`, `evt_…`,
`pol_…`, `lieu_…`) sont **référencées par leur identifiant** et jamais dupliquées.

**R3. Schéma SQLite indicatif** (même logique `source` / `citation` / `assertion` que le rapport 05, pour pouvoir
partager le code de l'ETL et de l'API) :

```sql
-- Types d'entités : vocabulaire contrôlé aligné sur schema.org et Wikidata
CREATE TABLE type_entite (
  id TEXT PRIMARY KEY,          -- 'personne','oeuvre','lieu','organisation','tradition','plat','aliment',
                                -- 'evenement','concept','technique','artefact','site_patrimonial','genre_musical',
                                -- 'langue','religion','institution','innovation','titre_politique'
  schema_org TEXT NOT NULL,     -- 'Person','CreativeWork','Place','Organization','Recipe','Event',
                                -- 'DefinedTerm','VisualArtwork','MusicGroup','MusicRecording','Book','Movie',
                                -- 'LandmarksOrHistoricalBuildings','CollegeOrUniversity'…
  wikidata_classe TEXT,         -- QID de classe de référence (vérifié avant usage)
  sensibilite_defaut TEXT NOT NULL DEFAULT 'faible'
);

CREATE TABLE entite (
  id TEXT PRIMARY KEY,          -- 'k_pers_kimbangu_simon'
  type_id TEXT NOT NULL REFERENCES type_entite(id),
  sous_type TEXT,               -- 'philosophe','plat_principal','instrument','reacteur'…
  wikidata_qid TEXT UNIQUE,     -- 'Q…' (NULL si absent de Wikidata)
  ref_histoire TEXT,            -- id dans rdcdata-histoire si l'entité y est définie
  debut_edtf TEXT, fin_edtf TEXT,
  debut_min INTEGER, fin_max INTEGER,     -- calculés par l'ETL (rapport 05)
  sensibilite TEXT NOT NULL DEFAULT 'faible',   -- faible|moderee|elevee (charte 05, point 8)
  statut TEXT NOT NULL DEFAULT 'brouillon',     -- brouillon|relu|valide|retire
  licence_faits TEXT NOT NULL DEFAULT 'CC0-1.0',
  maj_le TEXT NOT NULL
);

-- Libellés, alias, descriptions multilingues (fr, en, ln, sw-CD, ktu, lua…)
CREATE TABLE entite_nom (
  entite_id TEXT NOT NULL REFERENCES entite(id),
  locale TEXT NOT NULL, nom TEXT NOT NULL,
  type TEXT NOT NULL,           -- 'prefere'|'alias'|'endonyme'|'exonyme_colonial'|'pejoratif'(masqué)
  source_id TEXT, when_edtf TEXT
);
-- Les descriptions longues passent par la table générique `traduction` du rapport 05 (statuts, hash_source).

-- Relations du graphe (triplets qualifiés)
CREATE TABLE predicat (
  id TEXT PRIMARY KEY,          -- 'auteur_de','membre_de','ne_a','genre','ingredient','pratique_dans',
                                -- 'conserve_par','provient_de','influence','critique','inscrit_sur','invente_par'…
  wikidata_prop TEXT,           -- 'P50','P463','P19','P136','P186','P276','P195','P737'… (vérifié avant usage)
  schema_org_prop TEXT,         -- 'author','memberOf','birthPlace','genre','recipeIngredient'…
  inverse_id TEXT, sensibilite TEXT NOT NULL DEFAULT 'faible'
);
CREATE TABLE relation (
  id INTEGER PRIMARY KEY,
  sujet_id TEXT NOT NULL, predicat_id TEXT NOT NULL REFERENCES predicat(id),
  objet_id TEXT,                -- entité (k_…) ou identifiant histoire (per_/evt_/pol_/lieu_)
  objet_valeur TEXT,            -- littéral (quantité, texte court) si pas d'entité
  when_edtf TEXT,               -- validité temporelle (titre royal, appartenance à un orchestre…)
  rang TEXT NOT NULL DEFAULT 'normal',   -- 'prefere'|'normal'|'deprecie' (comme Wikidata)
  source_id TEXT,               -- obligatoire si sensibilite >= 'moderee' (contrôle en CI)
  statut TEXT NOT NULL DEFAULT 'brouillon'
);

-- Identifiants externes (alignements)
CREATE TABLE identifiant_externe (
  entite_id TEXT NOT NULL, schema TEXT NOT NULL,  -- 'wikidata','viaf','bnf','idref','musicbrainz','discogs',
                                                  -- 'glottolog','whc','ich','openalex','ror','met','si','europeana',
                                                  -- 'geonames','periodo','commons_category'
  valeur TEXT NOT NULL, verifie_le TEXT,
  PRIMARY KEY (entite_id, schema, valeur)
);

-- Liens vers les statistiques et le territoire (sans fusion des bases)
CREATE TABLE entite_territoire (
  entite_id TEXT NOT NULL, pcode TEXT NOT NULL,   -- P-code COD-AB 2026 (rapport 04)
  relation TEXT NOT NULL,       -- 'situe_dans'|'pratique_attestee'|'origine_attribuee'|'siege'|'ne_dans'
  source_id TEXT NOT NULL, when_edtf TEXT,
  methode TEXT NOT NULL         -- 'jointure_spatiale_etl'|'manuelle'|'wikidata_P131'
);
CREATE TABLE entite_indicateur (    -- ex. plat 'pondu' → production de manioc ; site → aires protégées
  entite_id TEXT NOT NULL, base TEXT NOT NULL,    -- 'agriculture','environnement','sante'…
  agregat_id TEXT NOT NULL, variable_id TEXT, justification TEXT
);

-- Médias : jamais hébergés sans licence vérifiée
CREATE TABLE media (
  id TEXT PRIMARY KEY, entite_id TEXT NOT NULL,
  type TEXT NOT NULL,           -- 'image'|'son'|'video'|'document'|'modele3d'
  mode TEXT NOT NULL,           -- 'heberge'|'lien'|'commons'|'iiif'
  url_source TEXT NOT NULL,     -- page de l'institution / fichier Commons
  r2_key TEXT,                  -- uniquement si mode = 'heberge'
  licence_spdx TEXT,            -- 'CC0-1.0','CC-BY-4.0','CC-BY-SA-4.0'… ou NULL
  rights_statement TEXT,        -- URI rightsstatements.org si pas de licence CC
  auteur TEXT, detenteur TEXT, credit_ligne TEXT NOT NULL,
  verifie_par TEXT, verifie_le TEXT, sha256 TEXT,
  restriction_culturelle TEXT   -- 'restes_humains'|'objet_sacre'|'consultation_requise'|NULL
);

-- Synchronisation avec Wikidata
CREATE TABLE wikidata_sync (
  qid TEXT PRIMARY KEY, lastrevid INTEGER, recupere_le TEXT,
  r2_snapshot_key TEXT,         -- JSON brut versionné dans R2
  etat TEXT NOT NULL            -- 'a_jour'|'diff_a_revoir'|'conflit'|'supprime'
);
CREATE TABLE contribution_sortante (   -- file des contributions vers Wikidata et Commons
  id INTEGER PRIMARY KEY, cible TEXT, qid TEXT, propriete TEXT, valeur TEXT,
  source_url TEXT NOT NULL, statut TEXT, editeur_humain TEXT, envoye_le TEXT
);
-- + tables source / citation / assertion identiques à celles du rapport 05
```

Règles associées :

1. **Pas de colonne démographique** sur les entités culturelles. Le lien vers un territoire porte une **relation
   explicite** (`pratique_attestee`, `origine_attribuee`) et une **source** ; on ne déduit jamais « plat d'une ethnie »
   ni « religion d'une province ».
2. Les **assertions concurrentes** (date de naissance, nombre de fidèles, titres de la Ligue des champions, datation
   d'Ishango) passent par `assertion`, comme dans le rapport 05.
3. **Sortie web** : chaque page d'entité émet du **JSON-LD schema.org** avec `sameAs` vers Wikidata, VIAF, BnF,
   MusicBrainz, etc. Recette = `Recipe` (sous-type de `HowTo` / `CreativeWork`), avec `recipeIngredient`,
   `recipeCuisine`, `nutrition` (https://schema.org/Recipe) [confirmé].
4. **API** : espace de noms `/v1/connaissance/…` (`/entites/{id}`, `/entites?type=&pcode=`, `/relations?sujet=`,
   `/recherche`), et un export complet en **JSON Lines et N-Triples** dans R2 (`donnees.rdcdata.org/connaissance/`).
5. **Recherche** : les libellés et alias multilingues alimentent `rdcdata-recherche` (FTS5, rapport 02).
6. **Fiche province** : le Worker assemble les statistiques (bases thématiques) et la culture (`entite_territoire`) :
   sites patrimoniaux, langues (Glottolog), cuisine, institutions, personnalités nées dans la province. Le lieu de
   naissance d'une personne n'est **jamais** présenté comme une appartenance ethnique.

**R4. Synchronisation avec Wikidata sans en dépendre.**
1. **Sélection** : une quinzaine de requêtes SPARQL bornées par semaine (par type : `P17`/`P27` = Q974, sites, œuvres,
   etc.), chacune sous les 60 s, en série (jamais plus de 2 en parallèle), avec le User-Agent conforme
   `rdcdata-etl/x.y (https://rdcdata.org/contact) python-requests/…`, en respectant `Retry-After`. Les travaux
   universitaires passent par **query-scholarly** ou par **OpenAlex**.
2. **Récupération** des entités sélectionnées en JSON, par petits lots, avec stockage brut dans R2, versionné par
   `lastrevid` [déduit : l'endpoint `Special:EntityData` n'a pas été relu pendant la mission].
3. **Diff** : les changements Wikidata deviennent des **propositions** dans la file éditoriale (`rdcdata-admin`). Ils
   n'écrasent jamais un champ relu par un humain.
4. **Le site ne fait aucun appel à Wikidata à l'affichage** (cache, quotas, disponibilité).
5. **Phase 3** : filtrage complet du dump JSON (environ 130 Gio compressés) dans un Container, si les limites de disque
   des Containers le permettent [non vérifié], complété par les dumps incrémentaux quotidiens.
6. **Migration** vers WDQS v2 avant **juin 2027** (fin de garantie du v1).

**R5. Contribuer en retour.**
- **Faits structurés de rdcdata en CC0** : Wikidata n'accepte que des données compatibles CC0. Cela demande une
  **exception à la règle générale CC BY 4.0** des données produites par rdcdata (rapport 06), limitée aux faits du graphe.
  Les textes éditoriaux restent en CC BY 4.0.
- Contributions **humaines** au départ (OpenRefine, QuickStatements) avec des références (`P248` « affirmé dans »,
  `P854` URL, `P813` date de consultation [numéros : déduit]). Un **bot** seulement après approbation selon la politique
  Wikidata:Bots.
- **Partenariat avec WMDRC-UG et WikiLinguila** : campagnes sur les philosophes (32 seulement dans Wikidata), les
  peintres, les sites patrimoniaux (Wiki Loves Monuments RDC), les libellés en `ln`, `sw`, `lua` et `ktu`.
- **Commons** : photos produites par rdcdata ou par des partenaires sous **CC BY 4.0 ou CC0**. Pas de téléversement de
  photos de monuments ou d'œuvres récentes protégées (pas de liberté de panorama), ni d'objets sacrés ou de restes humains.
- Périodes vers **PeriodO** (rapport 05).

### 3.3 Livrable (c) — Règles de licence pour images, sons et textes

| Cas | Règle | Fondement |
|---|---|---|
| **Métadonnées** CC0 / Licence ouverte (Wikidata, Met, SI, Europeana, MusicBrainz core, Discogs, BnF) | Intégrées ; attribution pour la BnF ; provenance par champ (`source_id`) | §§ 2.2.3, 2.3.1, 2.4.2 |
| Métadonnées NC (D-PLACE CLDF, MusicBrainz supplementary, AfricaMuseum, British Museum) | **Pas d'intégration** dans le graphe CC0 ; lien, ou jeu isolé et étiqueté NC (D-PLACE) | Rapports 05 et 06 ; licences lues |
| **Images CC0 / domaine public** (Met `isPublicDomain`, SI CC0, Commons PD/CC0) | **Hébergées** dans R2 (dérivés redimensionnés), avec crédit et lien vers la source | Licences CC0 confirmées |
| Images CC BY / CC BY-SA (Commons) | **Par défaut : lien** (règle du porteur). Option à décider : affichage avec attribution complète et licence (crédit, lien, mention de modification), jamais dans un paquet CC0 | CC BY §3 (rapport 06) |
| Images NC, ND, « tous droits réservés », droits non évalués (`CNE`, `UND`) | **Lien seulement**, sans vignette réhébergée | Conditions AfricaMuseum, BM, quai Branly |
| Œuvres congolaises protégées | Auteur mort depuis moins de 50 ans ou photo publiée depuis moins de 25 ans → lien ; pas de photo de monument récent (pas de liberté de panorama) | Ordonnance-loi 86-033, art. 28, 74, 77 |
| **Expressions du folklore** (motifs, chants traditionnels) | Description et métadonnées, pas d'enregistrement reproduit ; mention « folklore — droit de l'État (art. 14) » ; consultation CARE pour les peuples autochtones | Art. 14 ; principes CARE |
| **Restes humains, objets sacrés ou secrets** | **Aucune image** ; notice textuelle, sensibilité « élevée », relecture nommée | Charte 05 ; loi belge (restes humains exclus) |
| **Sons** (rumba, archives ILAM, Folkways, 78 tours) | **Métadonnées seulement** + lien vers une écoute licite ; jamais d'hébergement ni d'extrait sans licence écrite | Droits d'auteur et droits voisins ; procès du Great 78 |
| **Textes** | Textes rédigés par rdcdata en CC BY 4.0 ; citations courtes et attribuées ; pas de reprise de Wikipedia (CC BY-SA) dans nos notices sauf section séparée et étiquetée ; pas de reprise des textes de l'UNESCO ou de Pew au-delà de l'extrait | Conditions Pew, UNESCO, Commons |
| **Faits du graphe** | Publiés en **CC0** (pour contribuer à Wikidata) | R5 |
| Vocabulaire de droits | `licence_spdx` + `rights_statement` (URI RightsStatements.org) + `credit_ligne` obligatoire ; contrôle CI : `mode = 'heberge'` ⇒ licence ∈ {CC0-1.0, PDM, NoC-US vérifié} | § 2.9 |

### 3.4 Livrable (d) — Contenus phares pour faire de rdcdata la référence

1. **Atlas des langues du Congo** : points Glottolog (CC BY), familles, statut (4 langues nationales), noms dans chaque
   langue ; aucune donnée de locuteurs par ethnie. Appui : rapport 05 (§ 2.5).
2. **Carte du patrimoine** : 5 biens du patrimoine mondial avec la **série annuelle du statut « en péril »** et les
   références de décisions, liste indicative, rumba (2021), monuments et sites nationaux, photos libres de Wiki Loves
   Monuments ; lien vers les indicateurs environnementaux (aires protégées, déforestation : rapport 09).
3. **Chronologie interactive de la rumba au ndombolo** : orchestres, labels, enregistrements (MusicBrainz, Discogs,
   Wikidata), liens d'écoute licites, généalogie des musiciens (relation `membre_de` datée).
4. **« Le Congo dans les musées du monde »** : agrégateur des objets d'origine congolaise (Met et SI en CC0 avec images ;
   Europeana en métadonnées ; liens vers AfricaMuseum, BM, quai Branly), provenance et **suivi des restitutions**
   (lois belge de 2022 et française de 2026, traités, décisions publiées).
5. **Paysage religieux** : répartition nationale EDS 2023-24 avec intervalles de confiance, comparaison avec Pew 2020
   (citée), chronologie des Églises (missions, kimbanguisme, réveil), sans carte fine.
6. **Bibliothèque de la pensée congolaise** : philosophes, œuvres, concepts (bisoïté, ethnophilosophie, herméneutique),
   graphe « critique / influence », notices bibliographiques (BnF, OpenAlex, Wikidata).
7. **Cuisine des 26 provinces** : plats, ingrédients et noms vernaculaires ; composition nutritionnelle (table du bassin
   du Congo) ; lien vers la production agricole (FAOSTAT et statistiques provinciales).
8. **Le Congo des sciences** : Ishango, métallurgie de l'Upemba, croisettes, TRICO (1959), Ebola (Yambuku 1976 → Ebanga
   2020), robots de Kinshasa, mobile money ; frise reliée aux indicateurs (R&D, télécoms).
9. **Histoire des peuples** (avec le rapport 05) : migrations bantoues, peuples autochtones (contenus coconstruits selon
   CARE), royaumes comme patrimoine (regalia, capitales, titres).
10. **Sport** : palmarès des Léopards et des clubs, carte des stades, grands événements (1974).
11. **Fiche province enrichie** : statistiques + patrimoine + langues + cuisine + institutions + personnalités.
12. **Lexique culturel multilingue** (fr, ln, sw-CD, ktu, lua) pour les termes de la culture (instruments, plats, rites),
    relu par des locuteurs et contribué à Wikidata (libellés et lexèmes).

### 3.5 Recommandations transversales

- **R6. Gouvernance éditoriale** : comité de lecture par domaine (philosophie, musique, arts, religions, sciences) avec
  des universités congolaises (UNIKIN, UNILU), l'IMNC, l'Académie des beaux-arts et des organisations autochtones. Un
  contenu de sensibilité « élevée » exige une relecture nommée (charte 05, point 8).
- **R7. Ordre de mise en œuvre** : MVP = schéma `rdcdata-connaissance` + types + Wikidata (sélection RDC) + Glottolog +
  carte du patrimoine + religion EDS (tableau national) ; P2 = musées CC0, musique, bibliographie, cuisine ; P3 =
  partenariats, D-PLACE isolé, dump complet.
- **R8. Tests de CI** : relation sensible sans `source_id` → échec ; média hébergé sans licence libre → échec ; entité
  de type `groupe_patrimonial` ou `peuple` avec une valeur numérique de population → échec (charte 05, point 1).

---

## 4. Risques et points d'attention

- **Contamination de licences** : un seul champ NC (tags MusicBrainz, D-PLACE, AfricaMuseum) mélangé au graphe empêche
  de le publier en CC0 et de contribuer à Wikidata. Parade : provenance par champ et CI.
- **Droit congolais** : folklore appartenant à l'État, absence de liberté de panorama, photos protégées 25 ans. Le texte
  de l'ordonnance-loi n'a été lu que par la synthèse de Commons et doit être confirmé sur WIPO Lex ou au JO.
- **Religion** : instrumentalisation possible (sectes, islam et conflits dans l'Est). Les catégories publiées par l'EDS
  sont regroupées et ne couvrent que les 15-49 ans : ne pas les présenter comme la religion de toute la population.
- **Erreurs de pays** : confusions RDC / Congo-Brazzaville (auteurs, Sape, FESPAM, rumba conjointe) et Rwanda (Kagame).
- **Biais coloniaux** des collections et des attributions ethniques des musées ; objets issus de violences (constat de
  l'AfricaMuseum, rapport 05).
- **Dépendance à Wikidata** : quotas, fin du WDQS v1 en juin 2027, graphe scholarly séparé, vandalisme → copie locale
  et relecture.
- **Données culturelles mouvantes** : statut « en péril », palmarès, nombre de fidèles → assertions datées.
- **Sources difficiles d'accès** : UNESCO, Smithsonian, British Museum, Europeana Pro et le guide CIFOR ont bloqué les
  robots (403 ou défi). Plusieurs constats reposent sur des extraits (voir § 6).
- **Charge éditoriale** : un graphe « de référence » demande une équipe de relecture durable. Sans elle, mieux vaut
  moins d'entités mais vérifiées.

## 5. Questions ouvertes

1. Les **images CC BY / CC BY-SA** de Commons : lien seulement (règle actuelle) ou affichage avec attribution ?
2. Le porteur accepte-t-il de publier les **faits du graphe en CC0** (condition pour contribuer à Wikidata), par
   exception au CC BY 4.0 du rapport 06 ?
3. Conditions DHS pour publier une **répartition religieuse par province** calculée à partir des microdonnées ;
   sensibilité acceptée ?
4. Table de passage entre les 9 modalités du questionnaire EDS et les 7 catégories publiées (où sont les musulmans et
   les kimbanguistes ?).
5. Licence de la **table de composition du bassin du Congo (2023)** et disponibilité d'un fichier de données.
6. Texte officiel de l'**Ordonnance-loi 86-033** (WIPO Lex) : portée exacte de l'article 14 (folklore) pour des
   métadonnées et des descriptions ; existe-t-il une loi plus récente ?
7. Statut actuel « en péril » de Garamba, de la Réserve de faune à okapis et de Salonga ; années d'inscription à
   confirmer sur la page de l'UNESCO.
8. Date de publication de la loi belge au *Moniteur belge* et état du traité RDC–Belgique ; promulgation de la loi
   française de 2026 au JO.
9. Partenariats possibles avec l'**IMNC / MNRDC** (inventaire numérique ?), l'ILAM et l'AfricaMuseum (licence spécifique
   pour rdcdata ?).
10. Qui valide la liste des penseurs, artistes et musiciens « de référence » (comité R6) ?
11. Les limites de disque des **Containers** Cloudflare permettent-elles de filtrer le dump Wikidata complet ?
12. Faut-il une base D1 commune `rdcdata-sources` (sources, citations, assertions) partagée par `histoire` et
    `connaissance`, plutôt que deux copies du même schéma ?

## 6. Sources

| URL | Statut |
|---|---|
| /tmp/…/contexte.md ; rapports 02, 03, 05, 06 du dépôt | lus (rapport 05 en entier ; extraits des autres) |
| https://dhsprogram.com/pubs/pdf/FR393/FR393.pdf (EDS-RDC III 2023-2024, rapport final) | lu (téléchargé, texte extrait par pdftotext ; tableau 3.1, questionnaire Q130) |
| https://dhsprogram.com/pubs/pdf/PR156/PR156.pdf (indicateurs clés) | lu partiellement (recherche plein texte) |
| https://www.pewresearch.org/about/terms-and-conditions/ | lue |
| https://www.pewresearch.org/religion/2025/06/09/how-the-global-religious-landscape-changed-from-2010-to-2020/ | lue |
| https://www.thearda.com/about/terms-of-use | inaccessible (HTTP 404) |
| https://musicbrainz.org/doc/About/Data_License | lue |
| https://musicbrainz.org/doc/MusicBrainz_Database | lue |
| https://data.discogs.com/ | lue |
| https://www.wikidata.org/wiki/Wikidata:SPARQL_query_service/WDQS_graph_split | lue |
| https://www.wikidata.org/wiki/Wikidata:SPARQL_query_service/query_limits | lue (page historique, sans les limites) |
| https://www.mediawiki.org/wiki/Wikidata_Query_Service/User_Manual | lue (section Query limits) |
| https://www.wikidata.org/wiki/Wikidata:Database_download | lue |
| https://www.wikidata.org/wiki/Wikidata:Bots | lue partiellement (début de page) |
| https://query.wikidata.org/sparql (1 requête de comptage, 2026-12-28) | exécutée (HTTP 200) |
| https://foundation.wikimedia.org/wiki/Policy:Wikimedia_Foundation_User-Agent_Policy | lue |
| https://commons.wikimedia.org/wiki/Commons:Licensing | lue (100 000 premiers caractères) |
| https://commons.wikimedia.org/wiki/Commons:Copyright_rules_by_territory/Democratic_Republic_of_the_Congo | lue |
| https://rightsstatements.org/page/1.0/?language=en | lue |
| https://github.com/D-PLACE/dplace-data | lue |
| https://github.com/D-PLACE/dplace-cldf | lue |
| https://zenodo.org/records/17602181 | lue |
| https://github.com/metmuseum/openaccess | lue |
| https://metmuseum.github.io/ | lue |
| https://www.metmuseum.org/policies/image-resources | inaccessible (HTTP 429) |
| https://github.com/Smithsonian/OpenAccess | lue |
| https://www.si.edu/openaccess | inaccessible (HTTP 403) |
| https://europeana.atlassian.net/wiki/spaces/EF/pages/2385739812/Search+API+Documentation | lue partiellement |
| https://pro.europeana.eu/page/apis | inaccessible (HTTP 403) |
| https://www.britishmuseum.org/terms-use/copyright-and-permissions | inaccessible (HTTP 403) ; extraits de recherche |
| https://www.africamuseum.be/en/about_us/restitution | lue |
| https://www.africamuseum.be/en/legal/data_policy | lue |
| https://whc.unesco.org/en/statesparties/cd ; https://whc.unesco.org/en/syndication | inaccessibles (HTTP 403, défi anti-robot) |
| https://data.bnf.fr/fr/about | lue |
| https://docs.openalex.org/additional-help/faq → https://help.openalex.org/additional-help/faq | lue (sans information de licence) |
| https://help.openalex.org/hc/en-us/articles/24397285563671-About-the-data | lue (sans information de licence) |
| https://www.olympedia.org/static/about | lue |
| https://schema.org/Recipe | lue |
| https://www.cifor-icraf.org/publications/pdf_files/Books/FCT-Guide-EN.pdf | inaccessible (HTTP 403) |
| https://www.naturalsciences.be/en/museum/exhibitions-activities/250-years-of-natural-sciences/the-ishango-bone | extrait de recherche seulement |
| Extraits de moteur de recherche (non lus en entier) : ich.unesco.org (16.COM 8.B.8, élément 01711) ; whc.unesco.org (décisions 47 COM 7A.12, 48 COM 7A.49, FAQ 125/126) ; culture.gouv.fr (loi de restitution, 7 mai 2026) ; assemblee-nationale.fr ; brusselstimes.com ; allafrica.com ; africamuseum.be (PROCHE) ; *Modern Africa* (MNRDC) ; fao.org/infoods (WAFCT, Degroote 1966) ; ru.ac.za/ilam ; folkways.si.edu ; presse sur le Great 78 (Engadget, Bloomberg Law, Digital Music News) ; core.ac.uk et univ-paris1.fr (Tempels, Hountondji) ; acp.cd (Tshiamalenga) ; carleton.ca/*Nokoko* (Okolo Okonda) ; *Quest* (Ngoma-Binda) ; Universalis, EBSCO, SNL, Wikipedia (kimbanguisme) ; FAOLEX, HRW, Greenpeace, ACP, LEAP/UNEP (loi 22/030) ; Nikis 2021, *Journal of African History* (Upemba, Sanga, Katoto) ; World Nuclear News, Wikipedia (TRICO) ; Business Wire, NIH Frederick, Antibody Society, PreventionWeb (Muyembe, Ebanga) ; Al Jazeera, Quartz, Wikipedia (robots de Kinshasa) ; CIO Mag, ACP (ARPTC) ; Wikipedia, CAF, FIFA (TP Mazembe, Léopards) ; meta.wikimedia.org (WMDRC-UG) ; help.openalex.org/developers.openalex.org (tarifs, clés) ; europeana.eu et creativecommons.org (CC0 des métadonnées) ; quaibranly.fr et culture.gouv.fr (conditions) | extraits seulement |
