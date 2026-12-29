# 11 — Histoire longue en données : conflits armés, pouvoirs, élections, armées, guerres mondiales, épidémies et fléaux

> Mission 11 de l'état des lieux de rdcdata.org. Rédigé le 2026-12-28. Ce rapport complète le rapport 05 (périodisation,
> modèle `history`, charte éthique) et la partie conflits du rapport 03 (UCDP plutôt qu'ACLED). Il ne les répète pas.
> Il couvre aussi le complément demandé en cours de mission : élections, rébellions, changements de régime, coups d'État,
> armées et missions de l'ONU.
>
> Conventions (celles du rapport 05) :
> - **[confirmé]** : vérifié sur la page officielle ou primaire, lue pendant la mission.
> - **[extrait]** : lu dans un extrait de moteur de recherche d'une source officielle ou académique, page non ouverte.
> - **[source secondaire]** : encyclopédie, presse ou résumé.
> - **[déduit / non vérifié]** : raisonnement ou connaissance générale, non vérifié pendant la mission.
>
> Les dates suivent la syntaxe EDTF (`~` approximatif, `?` incertain, `/` intervalle, `..` ouvert ; voir rapport 05 § 2.3).

---

## 1. Résumé

1. **Il n'existe aucun jeu ouvert unique** qui couvre les conflits congolais de 1665 à 2026. UCDP (**CC BY 4.0**) couvre
   bien 1946–2025, mais **COW** (1816–2007) **interdit la redistribution** sans accord écrit. Pour l'avant-1946, la source
   ne peut être que **Wikidata (CC0)** plus une table de faits curée par rdcdata, chaque fait étant sourcé.
2. Côté pouvoirs : **V-Dem v16 est sous CC BY-SA 4.0** (attention au « partage à l'identique »). **Polity5 (CSP)** interdit
   la reproduction. **Archigos, WhoGov** et la page de données de **Powell & Thyne** n'affichent **aucune licence**. Les
   textes de Constitute sont sous **conditions non commerciales**, et la traduction anglaise de la Constitution de la RDC
   est **© Hein**.
3. Côté épidémies : l'OMS publie sous **CC BY-NC-SA 3.0 IGO**, ProMED est **propriétaire (© ISID, abonnement)**, et OWID
   est en **CC BY 4.0 pour ses propres données seulement**. La RDC a connu **16 épidémies d'Ebola de 1976 à 2025**. Une
   **17e, due au virus Bundibugyo**, est déclarée le **15 mai 2026** et reste active : 7 890 cas confirmés et 3 799 décès
   au 23 septembre 2026 selon l'OMS.
4. **Modèle proposé** : des entités `conflit`, `acteur`, `personne`, `fonction`, `mandat`, `gouvernement`, `election`,
   `force_armee`, `mission_paix`, `epidemie` et `fleau`, liées à Wikidata (QID) et aux identifiants UCDP. Les chiffres
   passent par une table **`bilan`** (fourchette basse, centrale et haute, méthode, source, plusieurs bilans par entité).
   Tout est rattaché au modèle `history` du rapport 05 (`source`, `assertion`, EDTF, sensibilité).
5. Règles clés : **citer plutôt que quantifier** (rapport Mapping, IRC face au Human Security Report). Pas d'étiquette
   ethnique sur les acteurs armés. Résultats électoraux officiels toujours **accompagnés des contestations
   documentées**. Lieux agrégés **au moins à l'échelle de la province** pour les événements de moins de 20 ans.

---

## 2. Constats détaillés

### 2.1 Jeux de données sur les conflits armés

| Jeu | Producteur | Couverture | Licence / conditions | Utilité pour la RDC | Statut |
|---|---|---|---|---|---|
| **COW War Data** (Inter-State v4.0, Intra-State v5.1, Extra-State v4.0, Non-State v4.0) | Correlates of War | **1816–2007** | Pas d'usage commercial ; **pas de redistribution à des tiers sans autorisation écrite** du directeur et de l'hébergeur ; citation obligatoire ; aucune licence nommée. Nouvel hébergeur depuis juillet 2026 : Paul Poast | Guerres de l'EIC (extra-étatiques), crise congolaise, Shaba, guerres de 1996–2003 | [confirmé] https://correlatesofwar.org/data-sets/ |
| **UCDP/PRIO Armed Conflict** v26.1 | Uppsala / PRIO | **1946–2025** | **CC BY 4.0**, libre réutilisation et redistribution avec citation des publications | Conflits étatiques en RDC depuis 1960 | [confirmé] https://ucdp.uu.se/downloads/ |
| **UCDP GED** v26.1 (+ Candidate mensuel 26.0.x, jusqu'à novembre 2026) | Uppsala | **1989–2025** (+ 2026 provisoire) | CC BY 4.0 | Événements géolocalisés, à agréger par province (rapport 03) | [confirmé] idem |
| **UCDP Non-State Conflict** v26.1 | Uppsala | 1989–2025 | CC BY 4.0 | Affrontements entre groupes armés (Ituri, Kivu…) | [confirmé] |
| **UCDP One-sided Violence** v26.1 | Uppsala | 1989–2025 | CC BY 4.0 | Violences contre les civils, par acteur | [confirmé] |
| **UCDP Battle-Related Deaths**, **Dyadic**, **Actor**, **Onset**, **Conflict Termination**, **Peace Agreement** (1975–2021), **External Support (ESD)** (1975–2017), **Non-state Conflict Issues and Actors / External Support** (Afrique, 1989–2011), **MIC** (Afrique, 1993–2007) | Uppsala | voir colonne | CC BY 4.0 | **UCDP Actor** sert de référentiel d'identifiants pour les groupes armés. **ESD** documente les soutiens extérieurs | [confirmé] liste et versions lues |
| **Ethnic One-Sided Violence (EOSV)** | Uppsala | 1989–2013 | CC BY 4.0 | **À exclure** (charte du rapport 05 : pas de croisement entre ethnie et violence) | [confirmé] existence ; exclusion = recommandation |
| **Rapport Mapping du HCDH** (août 2010) | ONU (HCDH) | mars 1993–juin 2003, 617 incidents | Document ONU ; pas de base d'incidents publique trouvée | Cadre de référence 1993–2003 : on cite, on ne quantifie pas | Repris du rapport 05 ; https://www.ohchr.org/en/countries/drc/mapping-report et digitallibrary.un.org/record/709895 → **HTTP 403** |
| **Seshat — Equinox 2020** | Seshat | 374 entités politiques, 136 variables (selon un extrait) | **CC BY 1.0** (Zenodo) | Présence d'entités d'Afrique centrale (Kongo, Luba, Lunda) **non vérifiée**. Polaris2025 serait la version la plus récente [extrait] | [confirmé] licence https://zenodo.org/records/6642229 ; seshat-db.com → **HTTP 403** |
| **Brecke Conflict Catalog** | P. Brecke (Georgia Tech) | 1400–(~2000), ~3 708 conflits [extrait] | **Licence non trouvée** ; l'auteur le qualifie lui-même de « produit inachevé » [extrait] | Seule base systématique avant 1816 (guerres kongo, etc.), **à valider ligne par ligne** | [extrait] datahub.io/collections/war-and-peace |
| **PA-X Peace Agreements** | Univ. d'Édimbourg (PeaceRep) | 1990–fin 2025, 2 257 accords, mise à jour 01/04/2026 [extrait] | **CC BY-NC-SA 4.0**, sauf documents sous droits de tiers [extrait des conditions d'utilisation] | Lusaka 1999, Pretoria 2002, Goma 2008, 23 mars 2009, Doha 2025… | [extrait] https://www.peaceagreements.org/media/documents/Terms_of_Use.pdf |
| **Wikidata** | Wikimedia | sans limite | **CC0** (espaces Main, Property et Lexeme) | Pivot d'identifiants (QID) pour les conflits, batailles, personnes et fonctions | [confirmé] https://www.wikidata.org/wiki/Wikidata:Licensing |
| ACLED, Kivu Security Tracker | — | — | voir rapport 03 (CLUF propriétaire ; KST arrêté) | Non | Rapport 03 |
| CSP **MEPV** (Major Episodes of Political Violence) | Center for Systemic Peace | 1946–2018 | **© CSP ; reproduction interdite** sans autorisation écrite | Non (lien seulement) | [confirmé] https://www.systemicpeace.org/inscrdata.html |

**Wikidata pour les bilans** : la propriété **P1120** (« number of deaths ») accepte notamment comme qualificatifs P585
(date), P1480 (circonstances de la source), P459 (méthode de détermination), P1310 (affirmation contestée par) et P3680
(affirmation soutenue par). Wikidata peut donc stocker plusieurs bilans concurrents. Les propriétés P1339 (blessés),
P1446 (disparus) et P1590 (victimes) existent aussi. (https://www.wikidata.org/wiki/Property:P1120) [confirmé]

**Constat** : pour l'avant-1946, et surtout l'avant-1816, **aucun jeu ouvert et structuré n'est fiable** pour le
territoire congolais. rdcdata devra **construire sa propre table de faits** (un conflit, des dates, des acteurs, des
sources). L'amorce viendra de Wikidata (CC0), et les monographies académiques en assureront la validation. Les faits
isolés (une date, un nom, une issue) ne sont en principe pas protégeables en tant que tels, contrairement à une base de
données reproduite en masse [déduit / non vérifié : **avis juridique requis**, notamment sur le droit sui generis des
bases de données dans l'UE].

### 2.2 Conflits armés : principaux jalons et état des sources

Le rapport 05 a déjà établi Mbwila (29/10/1665), la guerre civile kongo (1665–1709), la traite orientale, la guerre
« arabe » (1892–janvier 1894), Berlin, l'annexion, l'indépendance, la sécession katangaise, 1965, le rapport Mapping,
Lusaka et Pretoria. Ce qui suit ajoute des éléments **sans les répéter**.

- **Résistances et mutineries sous l'EIC** : la « rébellion des Batetela » regroupe trois mutineries de la Force publique.
  Luluabourg en **1895** ; colonne Dhanis vers le Nil en **février 1897** (épisode de Ndirfi) ; fort de Shinkakasa près
  de Boma en **avril 1900**. Une insurrection de faible intensité se prolonge jusqu'en 1908 (selon Wikipedia). Les
  travaux de P. Salmon (1977) et les notes de H. Bodart sont des pistes académiques.
  (https://en.wikipedia.org/wiki/Batetela_rebellion ; https://congoforum.be/Upldocs/Bodart.pdf) [source secondaire]
- **Révolte des Pende (Kwilu, 1931)** : de **mai à septembre 1931**. L'étincelle usuelle est la mort de l'administrateur
  Maximilien Balot à Kilamba le **8 juin 1931**, suivie d'un tribunal militaire à Kandale en octobre 1931. **Aucun bilan
  humain consolidé n'a été trouvé.** Historiographie : Sikitele Gize (1976), L.-F. Vanderstraeten (2001), J. Marchal (2008).
  (https://acp.cd/culture/kwilu-la-revolte-des-pende-de-1931-demeure-un-symbole-de-resistance-anticoloniale/ ;
  https://congoforum.be/Upldocs/1931%20Révolte%20des%20Bapende.compressed.pdf) [source secondaire]
- **Kitawala et révolte de Masisi-Lubutu (1944)** : l'une des plus grandes insurrections de l'histoire coloniale. Référence
  académique : Lovens (1974), « La révolte de Masisi-Lubutu (Congo belge, janvier–mai 1944) », *Cahiers du CEDAF*.
  Le lieu de départ diverge selon les sources (Utanda ou Magoa). Le chef, Bushiri Lungundu, est exécuté en 1945.
  (https://www.cambridge.org/core/journals/africa/article/mukombozi-and-the-monganga-the-violence-of-healing-in-the-1944-kitawalist-uprising/A2C36F658E7251BFC32BF4555EDDCE1C ;
  https://dacb.org/stories/democratic-republic-of-congo/bushiri-lungundu/) [extrait + source secondaire] → EDTF
  `1944-01/1944-05`.
- **Rébellion Simba** : les dates **divergent** (1963–novembre 1965 ou janvier–novembre 1964 selon les listes). Ce cas
  justifie la table `assertion`. (https://en.wikipedia.org/wiki/Simba_rebellion ;
  https://en.wikipedia.org/wiki/List_of_conflicts_in_the_Democratic_Republic_of_the_Congo) [source secondaire]
- **Shaba I** : du **8 mars au 26 mai 1977**. **Shaba II** : à partir du **11 mai 1978** (selon Wikipedia ; Kolwezi
  envahie le 14 mai selon une revue militaire). Le ministère français des Armées date l'« **Opération Léopard** » du
  **17 mai au 16 juin 1978** ; « Bonite » est le nom du largage du 2e REP le **19 mai 1978**.
  (https://www.defense.gouv.fr/chemins-memoire/histoire-memoires/ressources-historiques/operations-exterieures/opex-travers-monde/kolwezi-17-mai ;
  https://en.wikipedia.org/wiki/Shaba_II) [extrait officiel + source secondaire]
- **Bilan de la deuxième guerre et de ses suites, un cas d'école de l'incertitude** :
  - L'IRC estime **5,4 millions de décès en excès** entre août 1998 et avril 2007 (fourchette de 3 à 7,6 millions),
    dont 2,1 millions après 2002.
  - Le Human Security Report Project (Simon Fraser, 2009–2010) conteste le taux de mortalité de référence. Sur les trois
    dernières enquêtes, il ramène l'estimation de 2,83 millions à **moins de 900 000**.
  - L'IRC maintient ses conclusions.
  (https://www.rescue.org/report/mortality-democratic-republic-congo-ongoing-crisis ;
  https://www.csmonitor.com/World/Africa/2010/0122/New-study-argues-war-deaths-are-often-overestimated) [extrait + presse]
  → **jamais un chiffre unique** : on publie deux lignes `bilan`, chacune avec sa méthode et sa source.
- **Est, 2025–2026 (M23/AFC)** :
  - accord de Washington entre la RDC et le Rwanda ;
  - accord-cadre de Doha entre le gouvernement et l'AFC/M23 (15 novembre 2025, selon La Libre) ;
  - prise d'Uvira le 10 décembre 2025 et retrait le 20 janvier 2026 (selon IPIS) ;
  - termes de référence signés à Doha le 2 février 2026 (ministère qatari des Affaires étrangères) ;
  - feuille de route après des pourparlers en Suisse du 17 au 21 août 2026 (Africanews).

  (https://mofa.gov.qa/en/qatar/latest-articles/latest-news/details/2026/02/02/... ;
  https://www.africanews.com/amp/2026/08/24/drc-m23-agree-peace-roadmap-as-doha-talks-seek-to-regain-momentum/ ;
  https://ipisresearch.be/weekly-briefing/thorny-issues-risk-jeopardising-the-us-brokered-peace-deal-between-the-drc-and-rwanda-but-can-regional-economic-integration-offer-solace/)
  [extraits ; **aucune information vérifiée sur décembre 2026**]. La prise de Goma (janvier 2025) et celle de Bukavu
  (février 2025) sont [déduit / non vérifié].

### 2.3 Pouvoirs, gouvernements, constitutions et régimes

| Jeu | Couverture | Licence / conditions | Statut |
|---|---|---|---|
| **Archigos** (Goemans, Gleditsch, Chiozza) | **1875–2025** ; v5.0 (jusqu'au 31/12/2025), v4.2 (corrige la v4.1, page datée « décembre 2026 », probablement une erreur), v4.1 (1875–2015), v2.9 | **Aucune licence ni condition d'utilisation** sur la page ; citation de l'article JPR 2009 « appréciée ». 5.0 : finesse des modes d'entrée et de sortie, liens de parenté, près de 1 000 pages de descriptions de cas | [confirmé] https://rochester.edu/college/faculty/hgoemans/data.htm |
| **WhoGov** (Nyrup & Bramwell, APSR 2020) | membres des gouvernements chaque mois de juillet, depuis **1966** ; v4.0 étendue à 2025 [extrait] | « publicly available », **aucune licence affichée** ; téléchargement par formulaire | [confirmé] page ; [extrait] couverture — https://politicscentre.nuffield.ox.ac.uk/whogov-dataset/download-dataset/ |
| **REIGN** (OEF) | mensuel, **janvier 1950–2021**, archivé | **Licence non trouvée** | [extrait] https://oefdatascience.github.io/REIGN.github.io |
| **V-Dem** v16 (mars 2026) | 1789– (v15 : 202 pays, 1789–2024 [extrait]) | **CC BY-SA 4.0** ; DOI 10.23696/vdemds26 | [confirmé] https://v-dem.net/data/the-v-dem-dataset/ |
| **Polity5** | 1946–2018 (1800–2018 en format cas) | **© CSP, reproduction interdite** sans accord | [confirmé] https://www.systemicpeace.org/inscrdata.html |
| **Coups (Powell & Thyne)** | ~500 tentatives depuis 1950, mise à jour continue [extrait] | Fichiers texte et Excel sur uky.edu ; **licence non vérifiée** (la page de données renvoie 404, le miroir datahub.io indique « no restriction ») | [extrait] https://www.uky.edu/~clthyn2/research.htm ; https://datahub.io/core/coups |
| **CSP Coups d'État** | 1946–2021 | © CSP (comme Polity) | [confirmé] |
| **Comparative Constitutions Project** : Constitutional Chronology v6.0 (depuis 1789, à jour 2025), Characteristics v5.0 | — | **Aucune licence explicite** sur la page de téléchargement | [confirmé] https://comparativeconstitutionsproject.org/download-data/ |
| **Constitute Project** | textes en vigueur | Conditions du site : « commercial use is expressly prohibited ». Un extrait de recherche mentionne aussi une CC BY-NC 3.0 Unported, **non retrouvée sur la page lue**. La traduction anglaise de la Constitution de la RDC (2005 révisée en 2011) est « **© 2012 William S. Hein & Co. All rights reserved** » | [confirmé] https://constituteproject.org/content/terms?lang=en ; https://www.constituteproject.org/constitution/Democratic_Republic_of_the_Congo_2011 |
| Rulers.org, WorldStatesmen | sites personnels | Droits d'auteur, non vérifiés | [déduit / non vérifié] |
| D. Henige, *Colonial Governors* (1970) | gouverneurs coloniaux | Ouvrage sous droits | [déduit / non vérifié] |

**Constats** :

- **Aucune base de « mandats » ouvertement licenciée** ne couvre à la fois les chefs d'État, les premiers ministres, les
  gouverneurs généraux (1908–1960) et les gouverneurs de province. **Wikidata (CC0)** est la seule base réutilisable
  sans restriction. On y modélise une fonction par P39 (« position held ») avec les qualificatifs P580 (début) et
  P582 (fin) [déduit : modèle Wikidata usuel, non relu pendant la mission]. Archigos, WhoGov et REIGN doivent servir de
  **contrôle croisé** (validation automatique des dates) et non être redistribués.
- Les textes constitutionnels de la RDC sont des actes officiels. La source à privilégier est le **Journal officiel** et
  la reproduction de l'Université Laval (rapport 05), pas la traduction de Constitute.

### 2.4 Élections (1957 → 2023)

| Source | Couverture | Licence / conditions | Statut |
|---|---|---|---|
| **IFES ElectionGuide** | scrutins nationaux | Usage libre « for personal and non-commercial purposes such as research and teaching », avec attribution et indication des modifications ; usage commercial sous licence ; surveillance, influence politique ciblée et marchés prédictifs interdits ; « © 2026 IFES » | [confirmé] https://www.electionguide.org/p/use/ (la page pays testée, id 54, est celle de la Côte d'Ivoire) |
| **CLEA** (Constituency-Level Elections Archive) | Release 18, 1788–2024, chambre basse (+ chambre haute) [extrait ICPSR] | Accès via ICPSR ou le site du projet ; **présence de la RDC non vérifiée** ; electiondataarchive.org → **HTTP 403** | [extrait] https://www.icpsr.umich.edu/web/ICPSR/studies/39687/staff |
| **« CEDAR »** | — | **Non identifié** : aucune base de ce nom trouvée (CLEA est la correspondance la plus proche). À préciser par le porteur | non trouvé |
| African Elections Database | Afrique subsaharienne, niveau national | Licence non vérifiée | [extrait] https://edesiderata.crl.edu/resources/african-elections-database |
| **CENI** (bosolo.ceni.cd) | 2023 et partielles de 2024 | **Aucune licence** ; pas d'export en masse | Rapport 03 |
| **Carter Center** (2011, 2018) | rapports d'observation | Documents publics, licence non vérifiée | [extrait] voir ci-dessous |
| **Mission d'observation de l'UA** (élections du 30/12/2018) | rapport | Document public | [extrait] https://au.int/sites/default/files/documents/38702-doc-rapport_de_la_mission_dobservation_electorale_de_lunion_africaine_pour_les_elections_generales_du_30_decembre_2018_en_republique_democratique_du_congo.pdf |
| **CENCO**, **SYMOCEL** | observation citoyenne 2018 et 2023 | Rapports non retrouvés en ligne pendant la mission | [non vérifié] |

**Faits établis** :

- **2011** (scrutin du **28 novembre 2011**) : le Carter Center juge les résultats présidentiels provisoires de la CENI
  (9 décembre) puis définitifs « **not credible** », sans pouvoir dire si le classement aurait changé. Il juge aussi les
  résultats législatifs « **lack credibility** » (février 2012). (https://www.CarterCenter.org/resources/pdfs/news/peace_publications/election_reports/drc-112811-elections-final-rpt.pdf ;
  https://cartercenter.org/news/pr/drc-022312.html) [extrait]
- **2018** (scrutin du **30 décembre 2018**) : la CENI proclame F. Tshisekedi élu avec **38,57 %**, devant M. Fayulu
  (34,8 %). Le **10 janvier 2019**, la CENCO (environ 40 000 observateurs, chiffre qu'elle avance elle-même) déclare que
  ces résultats « ne correspondent pas » à ses données, **sans publier de décompte**. M. Fayulu saisit la Cour
  constitutionnelle. (https://www.africanews.com/2019/01/10/congo-catholic-bishops-doubt-tshisekedi-s-victory-urge-calm ;
  https://www.crisisgroup.org/sites/default/files/8jan19-drcongo-.pdf) [presse / extrait]
- Scrutins à intégrer **après vérification** : municipales de décembre 1957 ; législatives de mai 1960 ; législatives
  de 1965 ; scrutins de 1970, 1977 et 1984 à candidat unique ; référendum constitutionnel de décembre 2005 ; élections
  générales du 30 juillet 2006 et second tour du 29 octobre 2006 ; scrutin du 20 décembre 2023. [déduit / non vérifié]

**Règle de neutralité** (complément de mission) : publier les résultats **officiels** (CEI, CENI, Cour suprême ou
constitutionnelle) avec leur source, puis, dans une table séparée `contestation`, les positions **publiques et
documentées** des observateurs et des recours. Aucune lecture ethnique et aucune carte croisant le vote avec une
appartenance. Pour la CENCO de 2018, on n'enregistre que ce qu'elle a déclaré, pas les « fuites ».

### 2.5 Rébellions et mouvements armés

Le référentiel d'acteurs doit venir de **UCDP Actor v26.1 (CC BY 4.0)**, qui fournit des identifiants stables, une
couverture depuis 1946 pour les conflits étatiques et depuis 1989 pour les conflits non étatiques et la violence
unilatérale, et Wikidata pour les QID. Liste indicative à charger, **dates à valider sur UCDP et Wikidata** :

| Acteur | Période indicative (EDTF) | Statut de la date |
|---|---|---|
| Insurgés « Simba » (Orientale) | `[1963,1964]/1965-11` | divergence (§ 2.2) [source secondaire] |
| Maquis muleliste (Kwilu) | `1963/1965?` | [déduit / non vérifié] |
| FNLC (Shaba I et II) | `1977-03-08/1978-06` | [source secondaire] |
| AFDL | `1996-10~/1997-05-17?` | rapport 05, non vérifié |
| RCD (et scissions), MLC | `1998-08/2003-06?` | [déduit / non vérifié] |
| CNDP | `2006?/2009-03-23` (accord du 23 mars 2009) | [déduit / non vérifié] |
| M23 puis AFC/M23 | `2012-04?/2013-11?`, puis `2021-11?/..` | [déduit / non vérifié] |
| ADF | `1995?/..` | [déduit / non vérifié] |
| CODECO | `2017?/..` | [déduit / non vérifié] |
| Kamuina Nsapu | `2016/2017` | rapport 05, non vérifié |
| Groupes Maï-Maï (pluriel, ensemble hétérogène) | `1993?/..` | [déduit / non vérifié] ; **un acteur par groupe**, pas d'agrégat « Maï-Maï » |
| FDLR, LRA (acteurs étrangers sur le sol congolais) | — | [déduit / non vérifié] |

**Prudence** : la description d'un groupe armé se limite à son nom, ses dates, sa zone (au moins la province), ses
alliances documentées et sa source. **Aucune appartenance ethnique n'est imputée**, même si la littérature le fait
(charte du rapport 05, points 1 et 6). Les qualifications pénales (crimes de guerre, terrorisme, génocide) ne sont
reprises que si elles émanent d'une juridiction ou d'un organe de l'ONU, avec citation. Les désignations de sanctions
(Conseil de sécurité, par exemple) peuvent être reprises **comme des faits datés**, avec leur source.

### 2.6 Changements de régime et coups d'État

- **Jeux** : Powell & Thyne (coups depuis 1950, licence à vérifier) ; CSP Coups 1946–2021 (© CSP, non réutilisable) ;
  V-Dem v16, dont les épisodes de transformation de régime (ERT) [déduit : ERT distribué avec V-Dem, non relu ; licence
  CC BY-SA 4.0 si c'est bien le cas] ; Archigos 5.0 (modes d'entrée et de sortie « finer-grained », [confirmé]).
- **Événements à modéliser** (type `changement_regime`, sous-type `coup_reussi | coup_echoue | assassinat | prise_armee |
  transition_negociee | election | revision_constitutionnelle`) :
  - 14 septembre 1960, première « neutralisation » par Mobutu ;
  - 24/25 novembre 1965, coup (dates concurrentes, rapport 05) ;
  - 17 mai 1997, prise de Kinshasa par l'AFDL ;
  - 16 janvier 2001, assassinat de L.-D. Kabila et succession ;
  - 30 juin 2003, gouvernement de transition 1+4 ;
  - 18 février 2006, Constitution ;
  - janvier 2019, première alternance par les urnes ;
  - 19 mai 2024, tentative de coup à Kinshasa.

  Toutes ces dates sont [déduit / non vérifié], sauf celle de 2006 (rapport 05).

### 2.7 Armées, forces de sécurité et missions de l'ONU

- **Filiation** : Force publique (EIC puis Congo belge) → ANC (1960) → FAZ (Forces armées zaïroises, vers 1971) → FAC
  (1997) → **FARDC**. La loi **04/023 du 12 novembre 2004** porte sur l'organisation générale de la défense et des forces
  armées [source secondaire, Wikipedia et un mémoire ; texte du Journal officiel non lu]. Les autres dates sont
  [déduit / non vérifié].
- **Dépenses militaires — SIPRI Milex** : couverture **1949–2025**, révisée le 27 avril 2026, mise à jour annuelle
  (https://www.sipri.org/databases/milex) [confirmé]. Usage non commercial libre au titre du « fair use », mais
  reproduction **limitée à moins de 10 % d'un jeu publié**. Usage commercial (y compris un site financé par la
  publicité) soumis à licence et redevance. DOI 10.55163/CQGC9685. La Banque mondiale redistribue l'indicateur
  `MS.MIL.XPND.GD.ZS` « sous les conditions du SIPRI ». (https://www.sipri.org/about/terms-and-conditions) [extrait]
  → l'ingestion de la série RDC seule (un pays sur environ 170) reste probablement sous le seuil de 10 %, mais c'est
  **[déduit / à faire confirmer par le SIPRI]**.
- **Effectifs** : aucune source ouverte fiable n'a été vérifiée (Military Balance de l'IISS : propriétaire, non vérifié).
- **Missions de l'ONU** : ONUC (1960–1964), MONUC (1999–2010), MONUSCO (depuis juillet 2010). Les pages
  peacekeeping.un.org (ONUC, MONUSCO) ont renvoyé **HTTP 403**. La page « Fatalities » annonce des statistiques par
  mission, par année et par nationalité jusqu'à mars 2026, « still under review » [extrait,
  https://peacekeeping.un.org/en/fatalities]. Le portail de données ouvertes du maintien de la paix propose des CSV et
  des XLS [extrait], mais **sa licence n'a pas été trouvée**. Le Peace & Security Data Hub (https://psdata.un.org/) est
  rendu en JavaScript et n'a pas pu être lu. Les dates et résolutions (S/RES/143 de 1960, 1279 de 1999, 1925 de 2010)
  sont [déduit / non vérifié].

### 2.8 Le Congo dans les guerres mondiales et la guerre froide

**Première Guerre mondiale**

- **Tabora** : les autorités civiles remettent la ville à la Force publique le **19 septembre 1916**, et Tombeur y entre
  le **20 septembre** (la « bataille » est datée du 8 au 19 septembre 1916). (https://en.wikipedia.org/wiki/Battle_of_Tabora)
  [source secondaire] → EDTF `1916-09-19` (reddition) et assertion concurrente `1916-09-20` (entrée).
- **Porteurs** : **plus de 250 000 Africains** recrutés comme porteurs, selon l'article de M. Pesek dans *1914-1918-online*
  [extrait]. L'AfricaMuseum parle de « milliers de soldats et dizaines de milliers de porteurs » morts [extrait]. **Aucun
  bilan précis consolidé.** Références : Enika Ngongo, *Revue belge d'histoire contemporaine* 2018 ; Belgian War Dead
  Register (https://www.wardeadregister.be/en/new-congo-1914-1918). Les porteurs sont la **population la plus touchée et
  la moins documentée** : c'est un sujet prioritaire, à traiter sous forme de fourchette.

**Seconde Guerre mondiale**

- **Abyssinie** : la Force publique entre en Afrique orientale italienne en mars 1941 (Asosa, Gambela). Siège de **Saïo**
  (Dembidolo). Demande d'armistice du général Gazzera le **3 juillet 1941**, capitulation formelle le **6 juillet 1941**
  (environ 6 000 à 6 454 prisonniers). Le **lieu de la signature diverge** (Saïo ou Gambela). (https://en.wikipedia.org/wiki/Siege_of_Sa%C3%AFo ;
  https://ibiblio.org/hyperwar/UN/Belgium/Ethiopia ; Papers Past, 16/07/1941) [source secondaire + presse d'époque]
- **Uranium de Shinkolobwe et projet Manhattan** : en 1940, Sengier fait expédier du minerai à Staten Island. Le stock y
  est estimé à **1 050, 1 200 ou 1 250 t selon les sources**. Accord de vente de septembre 1942 (environ 4 200 t en tout,
  selon l'Atomic Heritage Foundation), puis environ 3 000 t supplémentaires restées à Shinkolobwe. Le National Park
  Service documente l'entrepôt de Staten Island, ajouté au programme FUSRAP du DOE en mai 2020.
  (https://www.nps.gov/articles/000/staten-island-warehouse.htm ; https://ahf.nuclearmuseum.org/ahf/history/uranium-mining/ ;
  https://fas.org/publication/uranium-mining-u-s-nuclear-weapons-program-3/) [extraits] → exemple type de `bilan` à
  trois valeurs concurrentes.
- L'effort de guerre (caoutchouc, travail forcé) n'a pas été documenté par une source lue pendant la mission
  [non vérifié]. Piste : Commission spéciale « passé colonial » de la Chambre belge (2020–2022) [non vérifié].

**Guerre froide — sources primaires ouvertes**

- **FRUS** (Département d'État des États-Unis) :
  - *1961–1963, vol. XX, Congo Crisis* : 1994, documents 1–434, cinq sous-périodes de janvier 1961 à décembre 1963
    (https://history.state.gov/historicaldocuments/frus1961-63v20) [extrait] ;
  - *1964–1968, vol. XXIII, Congo, 1960–1968* : **2013**, **582 documents**, éd. Howland, Humphrey et Schwar, volume
    rétrospectif couvrant 1960–1968 (https://history.state.gov/historicaldocuments/frus1964-68v23) [confirmé].
  - Les sources sont disponibles en **TEI XML** sur GitHub et sont « **in the public domain and may be copied and
    distributed without permission** » (https://github.com/HistoryAtState/frus) [confirmé].
  - → **source de premier choix** pour des événements datés et citables document par document (identifiant stable
    `frus1964-68v23/dNNN`).
- **Commission d'enquête parlementaire belge sur l'assassinat de Lumumba** : **DOC 50 0312/006** (vol. I, experts),
  **0312/007** (vol. II, **16 novembre 2001**), 0312/008 (errata), 0312/009 (résolution) ; proposition 0312/001 du
  8 décembre 1999. (https://www.lachambre.be/FLWB/Pdf/50/0312/50K0312007.pdf) [extrait ; PDF non ouverts]. Documents
  parlementaires publics, licence de réutilisation **non vérifiée**. La date du 17 janvier 1961 et les conclusions
  (« responsabilité morale ») sont [déduit / non vérifié].
- **AfricaMuseum** : la bibliothèque « Congo indépendant » référence ces documents. Les archives (fonds Tombeur, Stanley,
  etc.) sont consultables, mais leurs licences n'ont pas été vérifiées.

### 2.9 Épidémies et fléaux

**Sources et licences**

| Source | Licence / conditions | Usage proposé | Statut |
|---|---|---|---|
| **OMS** (Disease Outbreak News, publications, AFRO) | **CC BY-NC-SA 3.0 IGO** pour les publications ; usage commercial sur autorisation ; classifications (CIM) en CC BY-ND 3.0 IGO. La politique de données (GHO) est une page distincte, non lue | Faits datés (déclaration, fin, bilans) cités par DON ; pas de recopie de texte | [confirmé] https://www.who.int/about/policies/publishing/copyright |
| **CDC** — historique des épidémies d'Ebola | Aucune mention de droits sur la page. Œuvre du gouvernement fédéral américain, donc probablement du domaine public [déduit] | Liste de contrôle des épidémies d'Ebola | [confirmé] contenu https://www.cdc.gov/ebola/outbreaks/index.html |
| **Our World in Data** | **CC BY 4.0** pour les données produites par OWID ; données de tiers soumises à la licence du fournisseur | Agrégats nationaux (paludisme, rougeole…), en vérifiant la source sous-jacente | [confirmé] https://ourworldindata.org/faqs |
| **ProMED** (ISID) | « © 2026 ISID. All Rights Reserved », abonnement payant, conditions appliquées strictement [extrait] | **Ne pas ingérer** ; lien seulement | [extrait] |
| **GIDEON** | Commercial [déduit / non vérifié] | Non | non vérifié |
| **Emerging Infectious Diseases** (CDC) | Licence non affichée sur la page ; probablement du domaine public [déduit] | Séries historiques citées | [confirmé] contenu |
| Littérature (PMC en accès ouvert) | Variable (CC BY fréquent) | Bilans historiques avec citation | au cas par cas |

**Ebola (et Bundibugyo) — 17 épidémies**

| # | Années | Zone | Cas / décès | Source |
|---|---|---|---|---|
| 1 | 1976 | Yambuku (Équateur) | 318 / 280 | CDC [confirmé] |
| 2 | 1977 | Tandala | 1 / 1 | CDC |
| 3 | 1995 | Kikwit | 315 / 254 | CDC |
| 4 | 2007 | Luebo, Mweka (Kasaï-Occidental) | 264 / 187 | CDC |
| 5 | 2008 | Mweka, Luebo | 32 / 15 | CDC |
| 6 | 2012 | Orientale (**virus Bundibugyo**) | 62 / 34 | CDC |
| 7 | 2014 | Boende (Équateur) | 69 / 49 | CDC |
| 8 | 2017 | Likati (Bas-Uele) | 8 / 4 | CDC |
| 9 | 2018 | Bikoro (Équateur) | 54 / 33 | CDC |
| 10 | 2018–2020 | Nord-Kivu, Ituri, Sud-Kivu (+ Ouganda) | 3 481 / 2 299 | CDC |
| 11 | 2020 | Mbandaka | 130 / 55 | CDC |
| 12 | 2021 (févr.–mai) | Biena (Nord-Kivu) | 12 / 6 | CDC |
| 13 | 2021 (oct.–déc.) | Beni | 11 / 9 | CDC |
| 14 | 2022 (avr.–juil.) | Mbandaka | 5 / 5 | CDC |
| 15 | 2022 (août–sept.) | Beni | 1 / 1 | CDC |
| 16 | 2025-09-04 / 2025-12-01 | Bulape (Kasaï) | 64 (53 confirmés, 11 probables) / **45** (OMS) ; UNICEF : 34 décès | CDC + OMS AFRO [extrait] ; **divergence notée** |
| 17 | **2026-05-15 / ..** | Ituri (Mongbwalu), puis 7 provinces et 63 zones de santé ; **virus Bundibugyo** ; USPPI déclarée le 16 ou 17 mai 2026 | **7 890 confirmés / 3 799 décès** au 23/09/2026 (OMS DON618) ; presse fin novembre : plus de 12 000 cas et plus de 6 000 morts (périmètre non précisé) | [confirmé] https://www.who.int/emergencies/disease-outbreak-news/item/2026-don618 ; presse [source secondaire] |

Le décompte « 16e » de 2025 et « 17e » de 2026 suppose que **l'épisode de 2012 (Bundibugyo) et le cas unique de 1977
sont comptés** : la numérotation officielle inclut donc des virus différents [déduit de la concordance CDC/OMS]. Le
modèle doit garder `rang_officiel` (le numéro donné par le ministère) distinct de l'agent pathogène.

**Autres maladies**

- **VIH** :
  - Worobey et al. 2008 (*Nature* 455:661–664) : échantillon **DRC60** (biopsie, Léopoldville, 1960) et **ZR59** (1959).
    Ancêtre commun du groupe M daté de **1908 (HPD à 95 % : 1884–1924)** ou **1921 (1908–1933)** selon le modèle.
    (https://pubmed.ncbi.nlm.nih.gov/18833279/) [extrait]
  - Faria et al. 2014 (*Science*) : ancêtre commun vers **1920 (IC bayésien 1909–1930)**, origine spatiale **Kinshasa
    (PP = 0,99)**. (https://pmc.ncbi.nlm.nih.gov/articles/PMC4254776 ; données Dryad doi:10.5061/dryad.nn952) [extrait]
  - → EDTF `[1908,1920,1921]` avec intervalles ; deux `assertion` concurrentes.
- **Mpox** :
  - premier cas humain documenté en **1970 à Basankusu** (enfant de 9 mois) [extrait académique] ;
  - clade Ib détecté en **septembre 2023 à Kamituga** (Sud-Kivu) ; record de 14 626 cas en 2023 [extrait] ;
  - USPPI déclarée en **août 2024**, levée le **5 septembre 2025** après la réunion du comité d'urgence du 4 septembre
    (https://www.who.int/news-room/speeches/item/who-director-general-s-opening-remarks-at-the-media-briefing---5-september-2025)
    [extrait officiel].
- **Peste (foyer de l'Ituri)** :
  - premiers cas confirmés en **1928** (J. Winderickx, près du lac Albert) ;
  - entre 2004 et 2014, la RDC déclare **54 % des cas mondiaux** ; foyer endémique stable dans 5 zones de santé de
    l'Ituri (Abedi et al., *EID* 24(2), 2018, https://pmc.ncbi.nlm.nih.gov/articles/PMC5782875) [extrait] ;
  - **Zobia 2005** (peste pulmonaire, camp minier) : 124 cas, 56 décès
    (https://www.cidrap.umn.edu/bioterrorism/plague-outbreak-highlighted-ongoing-problem-africa) [presse spécialisée].
- **Maladie du sommeil (THA)** :
  - déclaration d'épidémie de **1904**, camps d'isolement en Uele de 1903 à 1914 (Lyons, *Journal of African History*) [extrait] ;
  - la base du PNLTHA recense **tous les cas depuis 1926** ;
  - quasi-élimination vers 1960, pics en 1970 et 1986, **26 318 cas en 1998** (1 472 674 personnes dépistées), environ
    11 000 en 2003 (Lutumba et al., *EID* 11(9), 2005, https://wwwnc.cdc.gov/eid/article/11/9/04-1020) [confirmé] ;
  - → la base 1926– du PNLTHA est **la plus longue série épidémiologique connue pour la RDC** ; son accès est à demander.
- **Choléra, rougeole, paludisme, variole, grippe de 1918** : non documentés par une source lue pendant cette mission
  [non vérifié]. Piste : le Relevé épidémiologique hebdomadaire de l'OMS (depuis 1926) et les rapports de l'Organisation
  d'hygiène de la Société des Nations [déduit].

**Fléaux agricoles**

- **Striure brune du manioc (CBSD)** :
  - premiers symptômes signalés en **2002 ou 2003** (selon la revue) à Kinshasa et au Kongo-Central (INERA/IITA) ;
  - confirmation moléculaire du **virus UCBSV** dans l'Est par Mulimbi et al., *New Disease Reports* 26:11,
    **15 septembre 2012** (https://www.rtb.cgiar.org/publications/first-report-of-ugandan-cassava-brown-streak-virus-on-cassava-in-democratic-republic-of-congo/)
    [extrait] ;
  - → assertions concurrentes `[2002,2003]` pour la première observation.
- **Mosaïque du manioc (CMD)**, flétrissement bactérien du bananier, trachéomycose du caféier, chenille légionnaire
  d'automne, criquet nomade : **non vérifiés** pendant la mission. Pistes : recherches de l'INEAC (Yangambi), FAO,
  IRLCO-CSA [déduit / non vérifié].

---

## 3. Recommandations pour rdcdata.org

### Livrable (a) — Catalogue priorisé

Priorités : **P0** = MVP (T1 2027), **P1** = 2027, **P2** = plus tard, **L** = lien ou citation seulement (pas d'ingestion).

| # | Jeu | Domaine | Licence | Ingestion | Priorité |
|---|---|---|---|---|---|
| 1 | Wikidata | Tous (QID, personnes, fonctions, conflits) | CC0 | Oui (amorce + identifiants) | **P0** |
| 2 | Table de faits rdcdata (curée) | Conflits pré-1946, mandats coloniaux, épidémies | Données propres (licence rdcdata à choisir) | Oui | **P0** |
| 3 | UCDP ACD, Non-State, One-sided, Actor, Peace Agreement, ESD | Conflits 1946/1989– | CC BY 4.0 | Oui | **P0** |
| 4 | UCDP GED (agrégé par province × année) | Conflits 1989– | CC BY 4.0 | Oui, agrégé | **P0** (rapport 03) |
| 5 | FRUS (TEI XML) | Guerre froide 1960–1968 | Domaine public | Oui (métadonnées et liens par document) | **P0** |
| 6 | Liste des épidémies d'Ebola (CDC + OMS DON) | Épidémies | CDC probablement DP ; OMS NC (faits cités) | Faits uniquement | **P0** |
| 7 | V-Dem v16 (quelques indices) | Régimes 1789– | **CC BY-SA 4.0** | Oui, **dans un jeu séparé sous CC BY-SA** | P1 |
| 8 | Rapport Mapping (HCDH) | 1993–2003 | Document ONU | Citations et liens | **P0 (L)** |
| 9 | Commission Lumumba (Chambre belge) | 1960–1961 | Document parlementaire | Citations | P1 (L) |
| 10 | Archigos 5.0, WhoGov 4.0, REIGN | Dirigeants, gouvernements | Aucune licence | **Validation croisée uniquement**, pas de redistribution | P1 |
| 11 | Powell & Thyne | Coups 1950– | À vérifier | Validation, puis ingestion si licence ouverte confirmée | P1 |
| 12 | CCP Chronology v6.0 | Constitutions | Aucune licence explicite | Validation | P1 |
| 13 | Journal officiel / Laval | Textes constitutionnels | Acte officiel | Liens | P1 (L) |
| 14 | CENI + Cour constitutionnelle | Résultats électoraux | Aucune licence | Saisie manuelle des agrégats nationaux et provinciaux officiels | P1 |
| 15 | Carter Center, UA, UE, CENCO, SYMOCEL | Contestations | Documents publics | Citations | P1 (L) |
| 16 | IFES ElectionGuide | Élections | Non commercial + attribution | Validation | P1 |
| 17 | PA-X | Accords de paix | CC BY-NC-SA 4.0 | Liens (ou ingestion marquée NC) | P1 |
| 18 | SIPRI Milex (série RDC) | Dépenses militaires 1949– | Fair use < 10 %, non commercial | Après confirmation écrite du SIPRI | P2 |
| 19 | Données de maintien de la paix de l'ONU | ONUC, MONUC, MONUSCO | Licence non trouvée | Après vérification | P2 |
| 20 | Base THA du PNLTHA (1926–) | Épidémies | À négocier | Partenariat | P2 |
| 21 | OWID (indicateurs propres) | Santé longue durée | CC BY 4.0 (OWID) | Oui, après contrôle de la source amont | P2 |
| 22 | Seshat Equinox / Polaris | Royaumes | CC BY 1.0 (Equinox) | Si des entités congolaises existent | P2 |
| 23 | Brecke Conflict Catalog | Conflits 1400– | Inconnue | Repérage seulement | P2 (L) |
| 24 | COW Wars | Conflits 1816–2007 | **Redistribution interdite** | Validation interne ; demande d'autorisation si nécessaire | P2 |
| 25 | Polity5, CSP MEPV et Coups | Régimes | © CSP, reproduction interdite | **Non** | — |
| 26 | ProMED, GIDEON, ACLED | Épidémies, conflits | Propriétaires | **Non** | — |
| 27 | UCDP EOSV, données ethniques (EPR, etc.) | — | — | **Exclus par la charte** | — |

### Livrable (b) — Modèle de données

Principes :

1. On **étend** la base D1 `history` du rapport 05 (tables `source`, `citation`, `assertion`, `evenement`,
   `lieu_historique`, `entite_politique`, `periode`) sans la dupliquer.
2. On crée une base D1 **`gouvernance`** pour ce qui vit encore : mandats en cours, élections récentes, coups récents.
   Les deux bases partagent les mêmes identifiants. Ce qui date de plus de 20 ans est marqué
   `statut = 'reference_historique'`.
3. Les **séries numériques d'épidémies actuelles** (cas hebdomadaires de choléra, etc.) restent dans la base `health`.
   Seul le **catalogue d'épisodes** (une épidémie = une entité) va dans `history`.

```sql
-- ===== Acteurs et conflits (base history) =====
CREATE TABLE acteur (
  id TEXT PRIMARY KEY,              -- 'act_force_publique', 'act_m23'
  type TEXT NOT NULL,               -- etat|entite_precoloniale|force_coloniale|armee_nationale|groupe_arme|
                                    -- milice|mission_onu|puissance_etrangere|entreprise|organisation
  nom_principal TEXT NOT NULL,      -- forme officielle ou auto-désignation ; JAMAIS d'étiquette ethnique
  debut_edtf TEXT, fin_edtf TEXT,
  successeur_id TEXT REFERENCES acteur(id),        -- Force publique -> ANC -> FAZ -> FAC -> FARDC
  wikidata_qid TEXT, ucdp_actor_id INTEGER, cow_ccode INTEGER,
  sensibilite TEXT NOT NULL DEFAULT 'moderee'
);
CREATE TABLE acteur_nom (acteur_id TEXT, nom TEXT, langue TEXT, when_edtf TEXT, type TEXT); -- sigles, renommages

CREATE TABLE conflit (
  id TEXT PRIMARY KEY,              -- 'cnf_1892_guerre_arabo_swahilie', 'cnf_1998_deuxieme_guerre'
  type TEXT NOT NULL,               -- guerre_precoloniale|raid_traite|conquete_coloniale|resistance_anticoloniale|
                                    -- mutinerie|guerre_mondiale_theatre|secession|rebellion|guerre_interetatique|
                                    -- guerre_internationalisee|conflit_non_etatique|violence_unilaterale
  parent_id TEXT REFERENCES conflit(id),  -- ex. Tabora dans la campagne d'Afrique orientale
  debut_edtf TEXT NOT NULL, fin_edtf TEXT NOT NULL,          -- '..' si ouvert
  debut_min INTEGER, debut_max INTEGER, fin_min INTEGER, fin_max INTEGER,
  periode_id TEXT REFERENCES periode(id),
  wikidata_qid TEXT, ucdp_conflict_id INTEGER, cow_war_num INTEGER,  -- identifiants externes (pas de données COW)
  niveau_geo_min TEXT NOT NULL,     -- 'pays'|'adm1'|'adm2'|'lieu' : granularité maximale publiable
  sensibilite TEXT NOT NULL,        -- faible|moderee|elevee (charte 05, point 8)
  statut TEXT NOT NULL              -- 'reference_historique'|'en_cours'
);
CREATE TABLE conflit_acteur (
  conflit_id TEXT, acteur_id TEXT,
  camp TEXT,                        -- 'A'|'B'|'C'… (camps, sans jugement)
  role TEXT,                        -- belligerant_principal|soutien|mediateur|force_paix
  debut_edtf TEXT, fin_edtf TEXT, source_id TEXT NOT NULL
);
CREATE TABLE conflit_lieu (         -- jamais plus fin que conflit.niveau_geo_min
  conflit_id TEXT, lieu_id TEXT, pcode TEXT, role TEXT, source_id TEXT
);

-- ===== Bilans chiffrés : JAMAIS un chiffre unique =====
CREATE TABLE bilan (
  id INTEGER PRIMARY KEY,
  cible_type TEXT NOT NULL,         -- 'conflit'|'evenement'|'epidemie'|'fleau'
  cible_id TEXT NOT NULL,
  mesure TEXT NOT NULL,             -- morts_combat|morts_total|deces_exces|deplaces|refugies|prisonniers|
                                    -- cas_confirmes|cas_probables|cas_suspects|deces|depistes|tonnes
  valeur_basse REAL, valeur_centrale REAL, valeur_haute REAL,
  type_intervalle TEXT,             -- 'fourchette_source'|'IC95'|'HPD95'|'min_max_sources'|'aucun'
  perimetre_temps_edtf TEXT NOT NULL,   -- ex. '1998-08/2007-04'
  perimetre_geo TEXT,               -- 'pays'|pcode|lieu_id
  methode TEXT,                     -- enquete_mortalite|comptage_evenements|surveillance|archives|estimation
  source_id TEXT NOT NULL REFERENCES source(id),
  date_arrete TEXT,                 -- « au 23/09/2026 »
  preferee INTEGER NOT NULL DEFAULT 0,  -- au plus 1 par (cible, mesure, perimetre), justification obligatoire
  justification TEXT,
  conteste_par INTEGER REFERENCES bilan(id)   -- IRC <-> Human Security Report
);

-- ===== Pouvoirs (base gouvernance ; historique marqué) =====
CREATE TABLE personne (             -- UNIQUEMENT des personnes publiques dans l'exercice d'une fonction publique
  id TEXT PRIMARY KEY,              -- 'pers_lumumba_patrice'
  nom TEXT NOT NULL, naissance_edtf TEXT, deces_edtf TEXT,
  wikidata_qid TEXT, archigos_obsid TEXT, whogov_id TEXT       -- clés de validation croisée
);
CREATE TABLE fonction (
  id TEXT PRIMARY KEY,              -- 'fct_chef_etat', 'fct_gouverneur_general', 'fct_gouverneur_province'
  type TEXT NOT NULL,               -- souverain_precolonial|souverain_eic|gouverneur_general|chef_etat|
                                    -- chef_gouvernement|ministre|gouverneur_province|commandant_en_chef
  entite_politique_id TEXT,         -- pol_kongo, pol_eic, pol_congo_belge, pol_rdc, pol_zaire…
  wikidata_qid TEXT
);
CREATE TABLE gouvernement (
  id TEXT PRIMARY KEY,              -- 'gvt_1960_lumumba'
  nom TEXT, debut_edtf TEXT, fin_edtf TEXT, source_id TEXT
);
CREATE TABLE mandat (
  id TEXT PRIMARY KEY,
  personne_id TEXT NOT NULL, fonction_id TEXT NOT NULL,
  portefeuille TEXT,                -- pour les ministres
  unite_type TEXT NOT NULL,         -- 'pays'|'province_actuelle'|'province_coloniale'|'entite_precoloniale'
  unite_id TEXT NOT NULL,           -- pcode, lieu_id ou entite_politique_id
  gouvernement_id TEXT,
  debut_edtf TEXT NOT NULL, fin_edtf TEXT NOT NULL,        -- '..' si en cours
  mode_entree TEXT,                 -- election|nomination|succession|coup|prise_armee|interim|transition
  mode_sortie TEXT,                 -- fin_mandat|deces|assassinat|coup|demission|revocation|..
  source_id TEXT NOT NULL,
  statut TEXT NOT NULL              -- 'reference_historique'|'actuel'
);
CREATE TABLE constitution (
  id TEXT PRIMARY KEY,              -- 'cst_1960_loi_fondamentale', 'cst_2006'
  type TEXT,                        -- constitution|loi_fondamentale|acte_constitutionnel|revision
  adoption_edtf TEXT, vigueur_debut_edtf TEXT, vigueur_fin_edtf TEXT,
  parent_id TEXT,                   -- révision -> texte révisé
  texte_url TEXT, ccp_id TEXT, source_id TEXT
);

-- ===== Élections =====
CREATE TABLE election (
  id TEXT PRIMARY KEY,              -- 'elc_2018_presidentielle_t1'
  type TEXT,                        -- presidentielle|legislative|provinciale|municipale|referendum|senatoriale
  date_edtf TEXT NOT NULL, tour INTEGER,
  organe TEXT,                      -- 'CEI'|'CENI'|…
  proclamation_date TEXT, validation_organe TEXT, validation_date TEXT  -- Cour suprême / constitutionnelle
);
CREATE TABLE election_resultat (    -- résultats OFFICIELS uniquement, au niveau pays ou province
  election_id TEXT, niveau TEXT, pcode TEXT, candidat_ou_liste TEXT, personne_id TEXT,
  voix INTEGER, pourcentage REAL, sieges INTEGER, inscrits INTEGER, votants INTEGER,
  stade TEXT,                       -- 'provisoire'|'definitif'
  source_id TEXT NOT NULL
);
CREATE TABLE contestation (         -- positions publiques et documentées
  election_id TEXT, acteur TEXT,    -- observateur|candidat|parti|juridiction
  type TEXT,                        -- declaration_observation|recours|arret
  date_edtf TEXT, resume TEXT,      -- paraphrase neutre, jamais de chiffre non publié
  source_id TEXT NOT NULL
);

-- ===== Forces armées et missions =====
-- Les armées sont des « acteur » (type 'armee_nationale' / 'force_coloniale', chaînés par successeur_id).
CREATE TABLE mission_paix (
  id TEXT PRIMARY KEY,              -- 'msn_onuc', 'msn_monuc', 'msn_monusco'
  acteur_id TEXT REFERENCES acteur(id),
  resolution_creation TEXT, debut_edtf TEXT, fin_edtf TEXT, source_id TEXT
);
-- Effectifs et dépenses militaires = séries (serie_historique / observations) avec licence par source (SIPRI).

-- ===== Épidémies et fléaux (catalogue d'épisodes, base history) =====
CREATE TABLE epidemie (
  id TEXT PRIMARY KEY,              -- 'epi_ebola_2026', 'epi_peste_2005_zobia'
  maladie TEXT NOT NULL,            -- vocabulaire contrôlé + code CIM-11 (codes non modifiés : CC BY-ND)
  agent TEXT,                       -- 'Bundibugyo virus' ; QID Wikidata du taxon
  hote TEXT NOT NULL DEFAULT 'humain',  -- humain|animal|vegetal
  culture TEXT,                     -- pour les fléaux végétaux : manioc, banane, café…
  rang_officiel INTEGER,            -- « 17e épidémie » telle que déclarée
  debut_edtf TEXT NOT NULL, fin_edtf TEXT NOT NULL,
  declaration_date TEXT, fin_declaree_date TEXT,
  urgence_internationale TEXT,      -- intervalle EDTF de l'USPPI, si applicable
  niveau_geo_min TEXT NOT NULL,     -- 'adm1' ou 'zone_sante'
  wikidata_qid TEXT, sensibilite TEXT NOT NULL DEFAULT 'faible', statut TEXT NOT NULL
);
CREATE TABLE epidemie_zone (epidemie_id TEXT, pcode TEXT, zone_sante TEXT, source_id TEXT);
-- Les bilans d'épidémie vont dans la table bilan (cas confirmés, probables, décès, date d'arrêt).
```

**Règles associées** :

1. **Toute valeur chiffrée passe par `bilan`**, avec une source, une date d'arrêt et un intervalle quand il existe.
   L'interface affiche **la fourchette et le nombre de sources**. Si deux sources divergent, les deux sont visibles :
   par exemple Bulape 2025, 45 décès selon l'OMS et 34 selon l'UNICEF.
2. **Toute date discutée passe par `assertion`** (rapport 05) : Simba, Tabora 19 ou 20 septembre, Saïo 3 ou 6 juillet,
   coup de 1965 le 24 ou le 25 novembre, CBSD 2002 ou 2003, origine du VIH 1908 ou 1920.
3. **Granularité géographique** : `niveau_geo_min` est imposé par l'API. Pour un événement de moins de 20 ans dans
   l'Est, c'est au moins `adm1` (charte du rapport 05, point 7). Pour les épidémies, la zone de santé est admise, car
   l'OMS la publie déjà et l'information sert la santé publique ; c'est un choix à valider (§ 5).
4. **Identifiants externes** : on stocke `ucdp_conflict_id`, `cow_war_num` et les identifiants Archigos/WhoGov comme
   **clés de validation**. On ne republie **aucune variable** issue de COW, Archigos, WhoGov ou Polity.
5. **Validation automatique (CI)** : un script compare nos dates de mandats aux dates d'Archigos/WhoGov et de Wikidata,
   et nos conflits à UCDP (et à COW en usage interne). Tout écart de plus de 31 jours ouvre un ticket de relecture
   humaine. C'est l'**agent de validation** demandé par le porteur.
6. **Licences par jeu** : V-Dem va dans un jeu marqué **CC BY-SA 4.0**. PA-X et l'OMS sont marqués **NC**. Une page ne
   doit jamais fusionner une donnée NC dans un export présenté sous CC BY.
7. **API** : `/v1/histoire/conflits`, `/v1/histoire/epidemies`, `/v1/gouvernance/mandats`, `/v1/gouvernance/elections`.
   Chaque réponse porte `statut`, `licence`, `sources[]` et `sensibilite`.

### Livrable (c) — Frise des principaux conflits, pouvoirs et épidémies

Légende du statut : **C** confirmé · **E** extrait officiel ou académique · **S** source secondaire · **N** non vérifié ·
**R05** repris du rapport 05.

| Date (EDTF) | Événement | Statut | Incertitude |
|---|---|---|---|
| `1665-10-29` | Bataille de Mbwila (Kongo face au Portugal) | R05 (S) | — |
| `1665/1709` | Guerres civiles kongo | R05 (S) | bornes |
| `15XX/1867~` | Traite atlantique (Afrique centrale occidentale) | R05 | bornes |
| `1871-07-15` | Massacre de Nyangwe | R05 (S) | — |
| `1892/1894-01` | Guerre de l'EIC contre les commerçants zanzibarites | R05 (S) | — |
| `1895` | Mutinerie de Luluabourg (Batetela) | S | mois inconnu |
| `1897-02` | Mutinerie de la colonne Dhanis (Ndirfi) | S | — |
| `1900-04` | Mutinerie de Shinkakasa (Boma) | S | — |
| `1904` | Déclaration d'épidémie de maladie du sommeil (EIC) | E | — |
| `1908~` | Ancêtre commun du VIH-1 groupe M (Worobey 2008 : `1884/1924`) | E | modèle |
| `1914/1918` | Le Congo dans la Première Guerre mondiale (porteurs : plus de 250 000 recrutés) | E | bilan inconnu |
| `1916-09-19` | Reddition de Tabora à la Force publique (entrée de Tombeur le 20/09) | S | assertion |
| `1920~` | Ancêtre commun du VIH-1 à Kinshasa (Faria 2014 : `1909/1930`) | E | IC |
| `1926/..` | Début de la base de surveillance de la THA | C | — |
| `1928` | Premiers cas de peste confirmés en Ituri | E | — |
| `1931-05/1931-09` | Révolte des Pende (Kwilu) ; mort de Balot le `1931-06-08` | S | bilan inconnu |
| `1940/1945` | Seconde Guerre mondiale : effort de guerre, uranium | E/S | — |
| `1941-07-03` / `1941-07-06` | Saïo : armistice demandé, puis capitulation formelle | S | lieu discuté |
| `1942-09` | Vente du minerai de Shinkolobwe à l'armée américaine | E | tonnages (1 050 / 1 200 / 1 250 t) |
| `1944-01/1944-05` | Révolte kitawaliste de Masisi-Lubutu | E | lieu de départ |
| `1959` / `1960` | Échantillons VIH ZR59 et DRC60 (Léopoldville) | E | — |
| `1960-06-30` | Indépendance | R05 | — |
| `1960-07-11?/1963-01` | Sécession du Katanga | R05 | début |
| `1960-07/1964-06` | ONUC | N | — |
| `1960-09-14` | Première « neutralisation » par Mobutu | N | — |
| `1961-01-17` | Assassinat de Lumumba (commission belge 2001) | N | — |
| `[1963,1964]/1965-11` | Rébellion Simba | S | divergence |
| `1965-11-24` | Coup d'État de Mobutu | R05 | 24 ou 25 |
| `1970` | Premier cas humain de mpox (Basankusu) | E | — |
| `1976` | Ebola n° 1, Yambuku : 318 cas / 280 décès | C | — |
| `1977-03-08/1977-05-26` | Shaba I | S | — |
| `1978-05-11/1978-06` | Shaba II ; largage sur Kolwezi le `1978-05-19` | E/S | début |
| `1993-03/2003-06` | Période du rapport Mapping (617 incidents) | R05 | — |
| `1995` | Ebola n° 3, Kikwit : 315 / 254 | C | — |
| `1996-10~/1997-05-17?` | Première guerre du Congo | R05 (N) | — |
| `1998` | Pic de THA : 26 318 cas | C | — |
| `1998-08-02?/2003-06-30?` | Deuxième guerre du Congo | R05 (N) | — |
| `1998-08/2007-04` | Décès en excès : IRC 5,4 M (3–7,6 M) ; contesté par le HSR (< 0,9 M sur une sous-période) | E | **contesté** |
| `2002-12-17` | Accord global et inclusif de Pretoria | R05 | 16 ou 17 |
| `2005` | Peste pulmonaire à Zobia : 124 cas / 56 décès | S | — |
| `2006-02-18` | Constitution de la IIIe République | R05 | — |
| `2011-11-28` | Élections ; résultats jugés « not credible » par le Carter Center | E | — |
| `2012` | Ebola n° 6 (Bundibugyo, Orientale) ; confirmation de l'UCBSV dans l'Est | C/E | — |
| `2018-12-30` | Élections ; CENI : Tshisekedi 38,57 % ; contestation de la CENCO le `2019-01-10` | E/S | — |
| `2018/2020` | Ebola n° 10, Nord-Kivu/Ituri : 3 481 / 2 299 | C | — |
| `2023-09` | Clade Ib du mpox à Kamituga | E | — |
| `2024-08/2025-09-05` | USPPI mpox | E | début (jour) |
| `2025-09-04/2025-12-01` | Ebola n° 16, Bulape : 64 cas / 45 décès (UNICEF : 34) | C/E | décès |
| `2025-11-15` | Accord-cadre de Doha (gouvernement et AFC/M23) | S | — |
| `2026-05-15/..` | Ebola n° 17 (Bundibugyo) : 7 890 confirmés / 3 799 décès au `2026-09-23` | C | en cours |
| `2026-08` | Feuille de route RDC–AFC/M23 (pourparlers en Suisse du 17 au 21 août) | S | — |

### Recommandations numérotées

1. **Adopter Wikidata (CC0) comme pivot d'identifiants** pour les conflits, personnes, fonctions et épidémies, et UCDP
   (CC BY 4.0) comme **source principale des conflits depuis 1946**.
   *Justification* : ce sont les seules licences pleinement ouvertes vérifiées (wikidata.org/wiki/Wikidata:Licensing ;
   ucdp.uu.se/downloads).
2. **Ne pas redistribuer COW, Polity5/CSP, ProMED ni ACLED.** Utiliser Archigos, WhoGov, REIGN et CCP **en validation
   seulement** tant qu'une licence n'est pas obtenue par écrit.
   *Justification* : COW et CSP interdisent la redistribution sans accord ; les autres n'affichent aucune licence.
3. **Construire la table de faits rdcdata pour l'avant-1946** (royaumes, traites, EIC, révoltes, guerres mondiales),
   chaque fait avec au moins une source académique. La saisie se fait par des agents, puis un agent de validation
   distinct et une relecture humaine nommée vérifient les entrées sensibles.
   *Justification* : aucun jeu ouvert fiable n'existe (§ 2.1).
4. **Imposer la table `bilan` multi-sources** et interdire au niveau de l'API un champ « nombre de morts » unique.
   *Justification* : IRC face au HSR, Bulape OMS face à l'UNICEF, tonnages de Shinkolobwe ; P1120 de Wikidata accepte
   lui-même des bilans contestés (P1310).
5. **Ingérer FRUS (TEI, domaine public) dès le MVP**, avec un événement par document daté pour 1960–1968, lié à Lumumba,
   à l'ONUC et à Mobutu. C'est la source primaire ouverte la plus riche sur la guerre froide au Congo.
6. **Traiter Ebola comme le premier jeu « épidémies »** : 17 épisodes, sources CDC et OMS, `rang_officiel` séparé de
   l'agent pathogène. On l'étend ensuite à la peste, au mpox, à la THA et au choléra.
7. **Élections : officiel et contestations, jamais d'interprétation.** On saisit les résultats de la CEI/CENI et de la
   Cour, et on cite les observateurs (Carter Center, UA, UE, CENCO). Pas de résultats sous la province. Les bureaux de
   vote ne sont pas publiés au MVP (rapport 03).
8. **Demander par écrit** :
   - au SIPRI (série RDC 1949–2025) ;
   - au COW (s'il faut publier des variables) ;
   - au PNLTHA (base THA depuis 1926) ;
   - aux auteurs de Powell & Thyne et d'Archigos (licence).
9. **Isoler V-Dem dans un jeu CC BY-SA 4.0** et documenter l'obligation de partage à l'identique pour les dérivés.
10. **Exclure les jeux à dimension ethnique** (EOSV, EPR) et toute étiquette ethnique d'acteur armé, comme le prévoit la
    charte du rapport 05.
11. **Contribuer en retour** : les QID manquants (révolte des Pende, Masisi-Lubutu, épidémies d'Ebola numérotées) peuvent
    être créés sur Wikidata (CC0) avec références. Cela rend rdcdata citable et renforce l'interopérabilité
    [déduit ; décision du porteur].

---

## 4. Risques et points d'attention

- **Licences « silencieuses »** (Archigos, WhoGov, REIGN, Powell & Thyne, CCP, Brecke) : l'absence de licence n'est
  **pas** une autorisation. Le risque est d'en republier les variables par inadvertance. Parade : registre des licences
  et contrôle en CI.
- **ShareAlike et NC** : V-Dem (SA), PA-X et l'OMS (NC) peuvent « contaminer » des exports combinés. Parade : exports
  par jeu, avec leur licence propre.
- **Statut non commercial de rdcdata** : plusieurs sources (IFES, SIPRI, OMS, PA-X, COW) dépendent d'un usage non
  commercial. Toute monétisation, y compris par la publicité, ferait tomber ces usages.
- **Données en cours et volatiles** : l'Ebola de 2026 et la situation à l'Est changent chaque semaine. Les bilans doivent
  porter une `date_arrete`, et l'interface doit afficher « en cours ».
- **Instrumentalisation** des bilans de conflits, des acteurs armés et des résultats électoraux, en particulier pour 2018
  et 2023. Parade : citations exactes, pas de calcul propre, `contestation` séparée.
- **Sources de seconde main** : de nombreux jalons anciens (Batetela, Pende, Saïo, Tabora) ne reposent ici que sur
  Wikipedia ou la presse. **Ne pas publier sans vérification** dans une monographie (Marchal, Vanderstraeten, Lovens,
  Salmon, histoire officielle de Playfair, AfricaMuseum).
- **Personnes** : seules les personnes publiques dans l'exercice d'une fonction publique sont enregistrées. Pas de
  victimes nommées, pas de listes de combattants, pas de personnes privées.
- **Pages inaccessibles** : ohchr.org, digitallibrary.un.org, peacekeeping.un.org, seshat-db.com et
  electiondataarchive.org ont renvoyé une erreur 403. Plusieurs affirmations reposent donc sur des extraits.

## 5. Questions ouvertes

1. rdcdata sera-t-il formellement **non commercial** (structure associative, pas de publicité) ? Cela conditionne l'usage
   des données de l'OMS, de l'IFES, du SIPRI et de PA-X.
2. Quelle licence pour la **table de faits propre à rdcdata** : CC BY 4.0 ou CC0 (compatible avec un reversement à
   Wikidata) ?
3. À quoi correspond « **CEDAR** » cité par le porteur ? Aucune base de ce nom n'a été trouvée.
4. Faut-il publier les épidémies à l'échelle de la **zone de santé** (comme l'OMS) ou s'en tenir à la province ?
5. La présence de la RDC dans CLEA (et pour quels scrutins) reste à vérifier, de même que la licence de CLEA.
6. La licence du portail de données de maintien de la paix de l'ONU et du Peace & Security Data Hub reste à vérifier.
7. Peut-on accéder à la **base THA du PNLTHA (1926–)** et aux archives de la Force publique (MRAC, Archives africaines du
   SPF Affaires étrangères) ?
8. Il faut confirmer avec des sources primaires toutes les dates marquées N, en particulier : ONUC, MONUC et MONUSCO ;
   14/09/1960 ; 17/01/1961 ; 16/01/2001 ; 19/05/2024 ; filiation ANC, FAZ et FAC ; dates des rébellions du § 2.5 ;
   scrutins de 1957 à 1984, 2005, 2006 et 2023.
9. La numérotation officielle des épidémies d'Ebola (ministère de la Santé) inclut-elle bien 1977 et 2012 ? À confirmer
   sur un document du ministère.
10. Seshat contient-il des entités politiques congolaises ? Faut-il le solliciter ou contribuer des données ?

## 6. Sources

| URL | Statut |
|---|---|
| https://correlatesofwar.org/data-sets/ | lue |
| https://ucdp.uu.se/downloads/ | lue |
| https://ucdp.uu.se/country/490 | inaccessible (rendu JavaScript) |
| https://seshat-db.com/ | inaccessible (HTTP 403) |
| https://zenodo.org/records/6642229 | lue |
| https://www.ohchr.org/en/countries/drc/mapping-report | inaccessible (HTTP 403) |
| https://digitallibrary.un.org/record/709895 | inaccessible (HTTP 403) |
| https://rochester.edu/college/faculty/hgoemans/data.htm | lue |
| https://politicscentre.nuffield.ox.ac.uk/whogov-dataset/download-dataset/ | lue |
| https://v-dem.net/data/the-v-dem-dataset/ | lue |
| https://www.systemicpeace.org/inscrdata.html | lue |
| https://comparativeconstitutionsproject.org/download-data/ | lue |
| https://constituteproject.org/content/terms?lang=en | lue |
| https://www.constituteproject.org/constitution/Democratic_Republic_of_the_Congo_2011 | lue (partiellement) |
| https://history.state.gov/historicaldocuments/frus1964-68v23 | lue |
| https://history.state.gov/historicaldocuments/frus1961-63v20 | extrait de recherche |
| https://github.com/HistoryAtState/frus | lue |
| https://www.lachambre.be/FLWB/Pdf/50/0312/50K0312007.pdf (et 006, 008, 009, 001) | extrait de recherche (PDF non ouverts) |
| https://www.cdc.gov/ebola/outbreaks/index.html | lue |
| https://www.who.int/emergencies/disease-outbreak-news/item/2026-don618 | lue |
| https://www.who.int/about/policies/publishing/copyright | lue |
| https://ourworldindata.org/faqs | lue |
| https://wwwnc.cdc.gov/eid/article/11/9/04-1020 | lue |
| https://www.wikidata.org/wiki/Wikidata:Licensing | lue |
| https://www.wikidata.org/wiki/Property:P1120 | lue |
| https://www.sipri.org/databases/milex | lue |
| https://www.electionguide.org/p/use/ | lue |
| https://www.electionguide.org/countries/id/54/ | lue (Côte d'Ivoire, pas la RDC) |
| https://www.electiondataarchive.org/ | inaccessible (HTTP 403) |
| https://www.uky.edu/~clthyn2/coup_data/home.htm | inaccessible (HTTP 404) |
| https://peacekeeping.un.org/mission/past/onucB.htm | inaccessible (HTTP 403) |
| https://peacekeeping.un.org/en/mission/monusco | inaccessible (HTTP 403) |
| https://psdata.un.org/ | inaccessible (rendu JavaScript) |
| https://news.un.org/fr/story/2026/05/1158895 | lue |
| https://pages.ucsd.edu/~jmoore/publications/originaids.html | lue |
| https://afro.who.int/countries/democratic-republic-congo/news/democratic-republic-congo-declares-end-16th-ebola-outbreak | extrait de recherche |
| https://www.who.int/news-room/speeches/item/who-director-general-s-opening-remarks-at-the-media-briefing---5-september-2025 | extrait de recherche |
| https://pubmed.ncbi.nlm.nih.gov/18833279/ (Worobey 2008) | extrait de recherche |
| https://pmc.ncbi.nlm.nih.gov/articles/PMC4254776 (Faria 2014) | extrait de recherche |
| https://pmc.ncbi.nlm.nih.gov/articles/PMC5782875 (peste, Ituri) | extrait de recherche |
| https://www.cidrap.umn.edu/bioterrorism/plague-outbreak-highlighted-ongoing-problem-africa | extrait de recherche |
| https://www.cambridge.org/core/journals/journal-of-african-history/article/from-death-camps-to-cordon-sanitaire-the-development-of-sleeping-sickness-policy-in-the-uele-district-of-the-belgian-congo-190319141/5219FA5E652897DD974E3B86E546C8A5 | extrait de recherche |
| https://www.rtb.cgiar.org/publications/first-report-of-ugandan-cassava-brown-streak-virus-on-cassava-in-democratic-republic-of-congo/ | extrait de recherche |
| https://www.rescue.org/report/mortality-democratic-republic-congo-ongoing-crisis | extrait de recherche |
| https://www.csmonitor.com/World/Africa/2010/0122/New-study-argues-war-deaths-are-often-overestimated | extrait de recherche |
| https://www.peaceagreements.org/media/documents/Terms_of_Use.pdf | extrait de recherche |
| https://datahub.io/collections/war-and-peace (Brecke) | extrait de recherche |
| https://datahub.io/core/coups ; https://www.uky.edu/~clthyn2/research.htm | extrait de recherche |
| https://oefdatascience.github.io/REIGN.github.io | extrait de recherche |
| https://www.icpsr.umich.edu/web/ICPSR/studies/39687/staff (CLEA) | extrait de recherche |
| https://www.cartercenter.org/news/pr/drc-022312.html ; rapport final 2011 (PDF) | extrait de recherche |
| https://au.int/sites/default/files/documents/38702-doc-rapport_de_la_mission_dobservation_electorale_de_lunion_africaine_pour_les_elections_generales_du_30_decembre_2018_en_republique_democratique_du_congo.pdf | extrait de recherche |
| https://www.africanews.com/2019/01/10/congo-catholic-bishops-doubt-tshisekedi-s-victory-urge-calm | extrait de recherche |
| https://www.crisisgroup.org/sites/default/files/8jan19-drcongo-.pdf | extrait de recherche |
| https://www.sipri.org/about/terms-and-conditions | extrait de recherche |
| https://peacekeeping.un.org/en/fatalities | extrait de recherche |
| https://www.defense.gouv.fr/chemins-memoire/histoire-memoires/ressources-historiques/operations-exterieures/opex-travers-monde/kolwezi-17-mai | extrait de recherche |
| https://www.nps.gov/articles/000/staten-island-warehouse.htm ; https://ahf.nuclearmuseum.org/ahf/history/uranium-mining/ ; https://fas.org/publication/uranium-mining-u-s-nuclear-weapons-program-3/ | extraits de recherche |
| https://encyclopedia.1914-1918-online.net/?p=1088219 ; https://www.wardeadregister.be/en/new-congo-1914-1918 | extraits de recherche |
| https://acp.cd/culture/kwilu-la-revolte-des-pende-de-1931-demeure-un-symbole-de-resistance-anticoloniale/ | extrait de recherche |
| https://www.cambridge.org/core/journals/africa/article/mukombozi-and-the-monganga-the-violence-of-healing-in-the-1944-kitawalist-uprising/A2C36F658E7251BFC32BF4555EDDCE1C ; https://dacb.org/stories/democratic-republic-of-congo/bushiri-lungundu/ | extraits de recherche |
| https://mofa.gov.qa/en/qatar/latest-articles/latest-news/details/2026/02/02/the-government-of-the-democratic-republic-of-the-congo-and-the-alliance-fleuve-congo-sign-in-doha-the-terms-of-reference-stemming-from-the-international-conference-on-the-great-lakes-region | extrait de recherche |
| https://www.africanews.com/amp/2026/08/24/drc-m23-agree-peace-roadmap-as-doha-talks-seek-to-regain-momentum/ ; https://ipisresearch.be/weekly-briefing/... (accord de Washington) | extraits de recherche |
| Wikipedia EN (Batetela rebellion, Pende revolt, Simba rebellion, List of conflicts in the DRC, Shaba II, Battle of Tabora, Siege of Saïo, FARDC, Masisi-Lubutu revolt) | source secondaire, extraits de recherche |
