# Feuille de route : plan par étapes

> Version 2 (2026-12-29), qui remplace la liste de phases de la v1. Construite à partir des 12 rapports de
> `docs/01-etat-des-lieux/`, des ADR et des questions ouvertes. C'est un **plan** : il ne déclenche aucune
> implémentation. Chaque étape commence quand ses prédécesseurs (flèches du schéma) ont passé leur porte de sortie,
> ou plus tôt si ses entrées sont réunies.

## 1. Lecture du plan

Le projet avance par **étapes** (E0 à E10). Chaque étape a :

- un **objectif** en une phrase ;
- ses **entrées** : ce qui doit exister avant de commencer ;
- ses **livrables** ;
- une **porte de sortie** : des critères vérifiables, sans lesquels l'étape n'est pas terminée ;
- les **décisions du porteur** et les **démarches externes** qui la conditionnent ;
- ce qui est explicitement **hors périmètre**.

Cinq **pistes** avancent en parallèle à l'intérieur des étapes : données statistiques, histoire et connaissance,
plateforme, interface, gouvernance et partenariats. Les dates sont des cibles ; les portes, elles, ne se négocient
pas.

Les échelles de priorité des rapports (MVP/P2/P3 dans les rapports 03, 09 et 12 ; P0/P1/P2 dans le rapport 11)
sont remplacées par les numéros d'étape de ce document (correspondance en annexe B).

```mermaid
flowchart LR
  E0["E0 Fondation ✓"] --> E1["E1 Cadrage<br/>et décisions"]
  E1 --> E2["E2 Données<br/>du MVP"]
  E1 --> E3["E3 Histoire et<br/>connaissance du MVP"]
  E1 --> E4["E4 Interface<br/>du MVP"]
  E2 --> E4
  E3 --> E4
  E2 --> E5["E5 Préproduction<br/>(staging)"]
  E3 --> E5
  E4 --> E5
  E5 --> P{{"Porte de mise en ligne<br/>règles de réutilisation (ADR 0024) ·<br/>accord du porteur"}}
  P --> E6["E6 Mise en ligne<br/>du MVP"]
  E6 --> E7["E7 Ouverture<br/>et diffusion"]
  E6 --> E8["E8 Extraction<br/>documentaire"]
  E7 --> E9["E9 Ancrage<br/>institutionnel"]
  E9 --> E10["E10 Profondeur<br/>et échelle"]
  E8 --> E10
```

## 2. Calendrier cible

```mermaid
gantt
  title Calendrier cible (à revoir à chaque porte)
  dateFormat YYYY-MM-DD
  axisFormat %m/%Y
  section MVP
  E1 Cadrage et décisions          :e1, 2027-01-04, 3w
  E2 Données du MVP                :e2, after e1, 9w
  E3 Histoire et connaissance      :e3, after e1, 9w
  E4 Interface du MVP              :e4, 2027-02-01, 8w
  E5 Préproduction                 :e5, after e2 e3 e4, 4w
  E6 Mise en ligne (si porte OK)   :milestone, e6, 2027-04-26, 0d
  section Après le MVP
  E7 Ouverture et diffusion        :e7, 2027-05-31, 2027-12-31
  E8 Extraction documentaire       :e8, 2027-05-31, 2028-06-30
  E9 Ancrage institutionnel        :e9, 2028-01-01, 2028-12-31
  E10 Profondeur et échelle        :e10, 2029-01-01, 2030-12-31
  section Démarches (au moment du financement)
  ASBL, avis juridique, INS        :j1, 2028-01-01, 2028-12-31
```

**Le MVP technique peut être prêt fin avril 2027, un mois après la cible du T1 2027** : la préproduction ne
commence qu'une fois E2, E3 et E4 terminées. Tenir le T1 demanderait de réduire le MVP (moins d'indicateurs, pas de
carte) ; c'est une décision du porteur en E1. Le porteur a retenu le MVP complet (ADR 0023, point 13).

Le projet est mené pour l'instant comme un projet personnel, sans entité ni avis juridique ; l'ASBL, l'avis
juridique et la convention INS viennent avec la recherche de financements, en E9 (ADR 0023, point 11). Les chiffres
publiés par l'INS et les ministères sont repris comme faits, avec citation, sans copier les documents ni permettre
leur téléchargement en masse, et dans le respect des conditions propres à chaque source (ADR 0024 ; rapport 13).

## 3. Étapes

### E0 — Fondation (terminée, décembre 2026)

Catalogue déclaratif, modèle de données v2 et 22 ADR, référentiel territorial COD-AB 2026, pipeline local
(millésimes, révisions, exports), API v1, tests, CI sans secret, revues indépendantes. Détail : `README.md` et
`docs/05-revues/revue-de-la-fondation.md`.

### E1 — Cadrage et décisions (janvier 2027, environ 3 semaines)

**Objectif** : trancher ce qui fige des identifiants publics ou conditionne des licences, et lancer les démarches
longues.

**Entrées** : E0.

**Décisions du porteur** — **prises le 2026-12-29, voir l'ADR 0023** (le tableau garde le contexte de chacune) :

| Décision | Ce qu'elle débloque | Réf. |
|---|---|---|
| rdcdata non commercial (recommandé au MVP, sans publicité) | sources NC : OMS, FMI, D-PLACE, SlaveVoyages imputé, RWI, PA-X ; conditions de l'API Banque mondiale | Q1 ; 03 §5.2 ; 09 R8 ; 11 §5 |
| Licence des contenus produits : CC BY 4.0, CC0 pour les faits du graphe ? | export vers Wikidata ; table de faits historiques | Q2, Q6 ; 11 §5 Q2 ; 12 R5 |
| Validation des 25 domaines → taxonomie v1.0.0 (slugs figés) | URL publiques, traductions des libellés | Q4 ; 07 Q1 |
| Liste des ~30 indicateurs du MVP (base : rapport 03 §2.17, 30 retenus et 5 de réserve). Décidé : 31 indicateurs, dont E1 (pauvreté, ECVM 2024, portail de l'INS) et la réserve R2 (prix PAM) ; R5 (transferts budgétaires, PDF) passe en E8 (ADR 0023, 0025) | E2 entière | 03 §2.17 |
| Classe de licence des indicateurs agrégés DHS : l'API impose la citation sans clause contre la redistribution des agrégats (03 §2.2) ; le rapport 06 classe DHS en `contractual` tant que les conditions complètes ne sont pas lues | 20 des 30 indicateurs du MVP, leur téléchargement en masse | 03 §2.2 ; 06 R2, risque 3, Q5 |
| Granularité des épidémies (province ou zone de santé) ; résultats électoraux par circonscription (le niveau national et provincial est déjà décidé, ADR 0016 point 4) | E3, E7 | Q8, Q9 ; 11 R7 |
| Langues de l'interface au MVP : l'ADR 0015 prévoit fr, en, ln, sw-CD ; à amender si ln et sw dépendent de la relecture (annexe A, point 5). Variété de kikongo (`ktu` proposé) et de tshiluba ; qui traduit et relit | interface multilingue | Q5 ; 05 Q5 ; ADR 0015 |
| Séparateur des milliers (convention `fr-CD` pour toutes les langues ?) | affichage des chiffres | 05 Q6 ; 06 R21 |
| Contour national publié (principal ou `_em`, ~22 570 km² d'écart) | superficies et densités | 04 §5.9 |
| Statut juridique : ASBL congolaise, structure de soutien à l'étranger | mentions légales, convention INS, domaine | Q3 ; 08 R12 |
| Budget : Workers Paid (5 $/mois), domaine, temps de relecture humaine | E5, E8 | Q10 ; 08 R15, §2.5.3 |
| Périmètre du MVP si le T1 2027 doit être tenu (voir §2) | calendrier | — |

**Démarches** :

- comptes et clés gratuits, créés par le porteur : compte ERA5/CDS pour E2, jeton UCDP pour E3 (03 §2.11-2.12).
  La clé API DHS n'est pas nécessaire : sans clé, l'API rend 1 000 lignes par page, assez pour les 20 indicateurs
  du MVP (2026-12-30) ; elle se demande par courriel à api@dhsprogram.com si un jour il en faut plus ;
- glossaire statistique (environ 300 termes en 4 langues), traduit par IA et validé par le porteur (10 R13 ;
  ADR 0023, point 8) ;
- un historien pour relire l'axe des périodes (bornes de l'EIC, dates 1996-2006 marquées « ? ») (05 Q1-Q2, Q10),
  si possible ; sinon l'axe est publié avec ses incertitudes signalées ;
- reportés à la recherche de financements (E9) : avis juridique, ASBL, convention INS, comité de relecture et
  conseil scientifique (ADR 0023, point 11).

**Porte de sortie** :

- [x] chaque décision ci-dessus est écrite (ADR 0023, 2026-12-29) ;
- [x] la liste des indicateurs du MVP est écrite (ADR 0023, annexe) ; la collection `profils-provinciaux` se
      construit en E2 avec les agrégats ;
- [ ] jeton UCDP et compte ERA5/CDS créés par le porteur (clé DHS inutile, voir ci-dessus).

**Hors périmètre** : tout code de production ; toute ressource Cloudflare distante.

### E2 — Données du MVP, en local (janvier – mars 2027)

**Objectif** : charger les 31 indicateurs provinciaux (ADR 0023, annexe ; ADR 0025) et leurs compagnons nationaux, contrôlés et sourcés, en local.

**Entrées** : liste des indicateurs et classe de licence DHS (E1) ; décision non commerciale (pour les sources NC).

**Livrables** :

- fiches de sources vérifiées et datées **avant** toute ingestion, y compris les licences qui exigent une
  vérification manuelle : conditions complètes de DHS, GRID3, WOPR, DTM, IPC (03 R1, §5.3 ; 06 Q5 ; 09 §3.B) ;
- adaptateurs :
  - API DHS pour l'EDS 2023-24 (20 indicateurs du MVP en dépendent). La disponibilité provinciale se confirme
    par **une seule** requête de contrôle `breakdown=subnational` portant sur tous les identifiants, mise en cache ;
    deux identifiants à remplacer, `ML_ITNU_C_ITN` et `AN_ANEM_C_ANY` (03 §2.17, §5 Q4) ;
  - WOPR v5.0 (`admin.zip`), affiché à côté de COD-PS, jamais fusionné (09 R1) ;
  - OMS GHO, PAM (prix des marchés), WPP, FMI WEO (nationaux) ;
- module `raster_zonal` réutilisable (statistiques zonales, pondération par la population) pour VIIRS,
  Hansen GFC, CHIRPS v3 et ERA5 ; CHIRPS v2 s'arrête fin 2026 (09 R3, R6) ;
- contrôles prévus par l'ADR 0011 : charte qualité en 8 engagements (06 R8), validation pandera et Frictionless
  en CI (06 R13) ; seuils de publication proposés par le rapport 09 (couverture < 0,5 : non publié ; < 0,9 :
  alerte ; écart entre sources > 30 % : documenté), à fixer avec un statisticien (09 §3.B étape 6, Q5) ;
- chefs-lieux des provinces (seconde passe, ADR 0022 §2) et contrôle des orphelins entre bases ;
- superficies tirées de la variante `_em` de la COD-AB (ADR 0023, point 10), source indiquée ;
- test d'unicité de la clé canonique des séries (01 §4.4) ;
- notes visibles sur COD-PS 2020 (la somme des tranches d'âge s'écarte du total par sexe, jusqu'à 6,97 %)
  (01 §4.5) ;
- sonde par adaptateur (03 R12), lancée à la main en local ; une sonde hebdomadaire automatique fait des appels
  récurrents et attend l'accord du porteur (`CLAUDE.md`).

**Porte de sortie** :

- [ ] chaque indicateur du MVP est chargé, ou retiré de la liste avec la raison écrite ;
- [ ] aucune source sans fiche de licence datée ; aucune source `link_only` ou `none` servie en masse ;
- [ ] les divergences entre sources sont affichées (population : COD-PS, WOPR, Banque mondiale), jamais arbitrées
      en silence (ADR 0011) ;
- [ ] les indicateurs de thèmes sensibles (personnes déplacées P10) sont relus par le porteur, en attendant un
      comité de relecture (07 R8.6 ; ADR 0023, point 11) ;
- [ ] toutes les vérifications passent : catalogue, tests, `etl:dry`, réexécution identique ;
- [ ] revue indépendante par un agent, constats traités.

**Hors périmètre** : transferts budgétaires et toute donnée tirée d'un PDF (ils attendent la chaîne d'extraction,
E8 ; la pauvreté ECVM par province, publiée en CSV sur `ins.gouv.cd`, est au MVP, ADR 0025) ; séries antérieures à 2015 (il faut les tables 11 → 26
provinces, E7) ; ACLED (exclu sans accord écrit, ADR 0010) ; SNIS/DHIS2 (convention, E9).

### E3 — Histoire et connaissance du MVP, en local (janvier – mars 2027)

**Objectif** : publier un premier socle historique et des fiches de connaissance relus, sans aucune entorse à la
charte éthique (ADR 0016).

**Entrées** : jeton UCDP ; décisions sur la granularité et la licence des faits (ADR 0023). Sans comité de
relecture, seuls les contenus de sensibilité faible ou modérée sortent (ADR 0023, point 11).

**Livrables** :

- copie locale et versionnée de la sélection Wikidata « RDC » dans R2, requêtes bornées, jamais d'appel à
  l'affichage ; requêtes écrites pour WDQS v2, la garantie de v1 s'arrêtant en juin 2027 (12 R4, R4.6) ;
- langues : Glottolog 5.4 (12 R7) ;
- patrimoine : les 5 sites du patrimoine mondial, la série « en péril », la rumba (2021), par Wikidata, avec liens
  vers l'UNESCO (12 R7) ;
- chefs d'État et gouvernements, validés contre Archigos, WhoGov et Wikidata ; tout écart de plus de 31 jours ouvre
  une revue (11 §3(b) règle 5) ;
- conflits : UCDP (ACD, non étatique, unilatéral, acteurs, accords de paix) et GED agrégé par province et par an,
  sans étiquette ethnique (11 P0, R10) ;
- table de faits historiques antérieurs à 1946 (mandats coloniaux, jalons) : transcrits par un agent depuis une
  source citée, contrôlés par un agent de validation distinct, relus par un humain nommé pour les entrées sensibles ;
  rien ne repose sur la seule Wikipédia (11 R3, §4) ;
- archives diplomatiques FRUS 1960-1968 (domaine public), un événement par document (11 R5) ;
- épidémies : **catalogue des épisodes** (faits), en commençant par les 17 épisodes d'Ébola, puis peste, mpox,
  trypanosomiase, choléra. Les séries hebdomadaires tirées des rapports de situation attendent E8 (11 R6 ; annexe A,
  point 4) ;
- religion : tableau national de l'EDS 2023-24, avec intervalles de confiance, en précisant qu'il couvre les
  15-49 ans et en citant la question posée, si la classe de licence DHS le permet (12 R7, §4 ; 07 R8.3) ;
- file de relecture : brouillon → relu → publié, relecteur obligatoire (ADR 0018).

**Porte de sortie** :

- [ ] aucune assertion publiée sans citation ; aucun contenu « élevé » ou « sévère » sans relecteur nommé en
      interne ;
- [ ] aucun décompte rattaché à un peuple, aucun lieu plus fin que la province pour un événement violent de moins
      de 20 ans (vérifié par des tests) ;
- [ ] l'axe des périodes porte la mention de relecture de l'historien, ou ses incertitudes sont signalées ;
- [ ] revue indépendante, constats traités.

**Hors périmètre** : V-Dem, résultats électoraux, PA-X (E7) ; musées, musique, cuisine (E7 et après) ; contenu sur
les peuples autochtones avant la consultation prévue par CARE et la loi 22/030 (12 §2.7).

### E4 — Interface du MVP, en local (février – mars 2027)

**Objectif** : un site lisible sur un téléphone d'entrée de gamme, où chaque chiffre montre sa source.

**Entrées** : forme des données de E2 et E3 ; taxonomie v1.0.0 (E1) ; glossaire validé par le porteur.

**Livrables** :

- Astro sur Workers, Observable Plot, carte SVG des provinces rendue côté serveur ; MapLibre seulement à la
  demande (ADR 0013 ; 06 R22-R24) ;
- pages : indicateur, province, thème, sources (méta-catalogue), méthodes, licences, mentions légales,
  confidentialité, charte, calendrier, section « Histoire » séparée et marquée « référence historique »
  (06 R1, R6, R15 ; 08 R1) ;
- sur chaque chiffre : badge (officiel, international, compilé par rdcdata, modélisé), source, licence, bouton
  « Citer » ; tableau de données toujours disponible ; téléchargement CSV + `datapackage.json` + `CITATION.cff`
  (06 R4, R16 ; 08 R7) ;
- formulaire public de signalement et journal des corrections (ADR 0016 point 11), sans compte ; la page
  confidentialité décrit les données recueillies (06 §2.1.5) ;
- langues : interface et pages principales en français, anglais, lingala et swahili, traduites par IA et validées
  par le porteur ; nombres au format `fr-CD` (anglais : format anglais) (ADR 0023, points 8 et 9) ;
- description OpenAPI de l'API v1.

**Porte de sortie** :

- [ ] budget de performance tenu en mesure de laboratoire sur un téléphone d'entrée de gamme : ≤ 100 Ko par page
      sans carte (ADR 0013), LCP ≤ 2,5 s, INP ≤ 200 ms, CLS ≤ 0,1 ; le 75e centile réel se vérifie en E6
      (06 R18) ;
- [ ] audit WCAG 2.2 AA sans défaut bloquant ;
- [ ] avertissement « rdcdata n'est pas une autorité statistique » présent partout (ADR 0017) ;
- [ ] aucun libellé publié sans validation du porteur.

**Hors périmètre** : comptes utilisateurs, cookies (06 §2.1.5) ; comparateur, cartes interactives complètes,
graphiques intégrables (E7).

### E5 — Préproduction, staging (avril 2027, environ 4 semaines)

**Objectif** : prouver sur Cloudflare, hors production, ce que le local ne peut pas prouver.

**Entrées** : E2, E3, E4 terminées ; **accord explicite du porteur** pour créer les ressources distantes ;
Workers Paid souscrit par le porteur (budget approuvé, ADR 0023 point 12) ; domaine `rdcdata.org` comme zone Cloudflare (02 R15, §5.8), ce qui ne publie
rien à l'adresse du domaine. `CLAUDE.md` interdit aux agents toute commande `--remote` : le porteur lance lui-même
les commandes distantes, ou modifie `CLAUDE.md` pour le seul environnement de staging.

**Livrables** :

- vérifications non documentées (questions ouvertes 17 à 19 ; Q15 et Q16 sont hors MVP, l'ETL restant local) :
  - atomicité de `d1 execute --file` en distant ;
  - `WITHOUT ROWID` et index partiels ;
  - lecture par plages (Range) sur R2 avec un domaine personnalisé (04 §5.8) ;
  - `Intl` pour `fr-CD`, `sw-CD` et `ln` dans workerd ;
  - tokeniseur FTS5 pour le lingala et le swahili ;
- sécurité (ADR 0021) : Cloudflare Access sur le back-office (Zero Trust exige une carte bancaire, 02 §2.6),
  limitation de débit, Turnstile sur le formulaire de signalement, journal d'audit ; revue de sécurité ;
- exploitation (ADR 0020) : sauvegardes, **restauration testée**, surveillance des tailles, alertes de facturation
  configurées par le porteur (08 R15) ;
- mesures de latence depuis Kinshasa, Lubumbashi et Goma (`weur` ou `eeur`) (02 §5 Q9) ;
- workflow de déploiement manuel, soumis à approbation (ADR 0014).

**Porte de sortie** :

- [ ] toutes les vérifications ci-dessus réussies, ou contournées par une décision écrite ;
- [ ] une restauration complète réussie et documentée dans `docs/exploitation/` ;
- [ ] revue de sécurité sans point bloquant.

**Hors périmètre** : toute ressource de production ; les fonctions en bêta comme dépendance critique (réplication
en lecture D1, Workflows Python, AI Search) (02 §4.4).

### Porte de mise en ligne

Tous ces points sont requis, sans exception :

- [ ] règles de réutilisation respectées : sources sans licence en `link_only`, citées, sans copie des documents ;
      conditions propres à chaque source (BCC) ; aucun chiffre présenté comme « statistique officielle » ;
      procédure de retrait sur demande publiée sur `/sources` (ADR 0024) ;
- [ ] éditeur identifié dans les mentions légales (le porteur, en nom propre) ;
- [ ] pages licences, mentions légales, confidentialité et charte publiées en français ;
- [ ] formulaire de signalement et journal des corrections en service ;
- [ ] **accord explicite du porteur**, donné pour cette mise en ligne précise (`CLAUDE.md`).

### E6 — Mise en ligne du MVP (cible : fin avril 2027)

**Objectif** : ouvrir le site et l'API au public, sans incident de licence ni de sécurité.

**Entrées** : porte de mise en ligne franchie.

**Livrables** : déploiement de production manuel ; cache edge versionné ; DOI Zenodo par millésime, avec
`CITATION.cff` (08 R11 ; ADR 0017) ; compte d'organisation sur HDX ; journal des corrections tenu.

**Porte de sortie** :

- [ ] un mois d'exploitation sans incident majeur ;
- [ ] surveillance et alertes actives ;
- [ ] budget de performance vérifié au 75e centile réel (06 R18) ;
- [ ] premier bilan des usages (Cloudflare Web Analytics, sans cookie).

### E7 — Ouverture et diffusion (juin – décembre 2027)

**Objectif** : rendre rdcdata utile aux journalistes, aux chercheurs et aux ONG, dans cet ordre (08 R6).

**Entrées** : porte de sortie de E6.

**Livrables** :

- API publique documentée et à débit limité ; graphiques intégrables ; calendrier de diffusion public ; kit
  journalistes ; 2 ou 3 protocoles avec des médias de vérification (08 §3c) ;
- comparateur des sources de population (09 R2 ; 03 R8) ; tables 11 → 26 provinces et découpage adm-1988, puis
  séries EDS 2007 et 2013-14 (03 R3 ; 04 R4) ;
- histoire et connaissance : V-Dem (jeu séparé, CC BY-SA), résultats électoraux de la CENI et des autres sources,
  y compris par circonscription, côte à côte avec les contestations (ADR 0023, point 7), PA-X (11 P1) ; musées CC0, MusicBrainz, OpenAlex (12 P2) ;
- langues `ktu` et `lua` dès que des traducteurs sont trouvés (ADR 0015) ;
- candidature au registre des biens publics numériques (DPG) (08 §2.4).

**Porte de sortie** : objectifs d'usage fixés à l'entrée de l'étape, atteints ou analysés.

### E8 — Extraction documentaire (juin 2027 – juin 2028)

**Objectif** : publier des chiffres tirés de PDF sans jamais publier un chiffre faux.

**Entrées** : porte de sortie de E6 ; règles de réutilisation de l'ADR 0024 ; relecteurs disponibles (le coût est humain :
7 à 10 jours-personne par annuaire natif, 12 à 18 par annuaire scanné, rapport 10 §3(d)).

**Livrables** :

- jeu de référence d'environ 60 pages annotées (INS, BCC et Journal officiel, scans coloniaux) (10 R10) ;
- pilote sur l'Annuaire statistique 2020 et 30 pages du Bulletin officiel, deux méthodes indépendantes,
  temps de relecture mesuré (10 R11 ; ADR 0012) ;
- interface de relecture derrière Access, avec découpe d'image ; base `extraction` (10 R6) ;
- politique publique d'usage de l'IA (`/fr/methodes/ia`) (10 R12) ;
- ensuite : tableaux de l'ECVM 2024 au-delà de l'incidence provinciale, transferts budgétaires par province,
  rapports de situation épidémiques.

**Porte de sortie** :

- [ ] 100 % des divergences entre méthodes relues ; aucun chiffre publié sans le statut `verifie_humain` ;
- [ ] taux d'erreur mesuré sur le jeu de référence, sous le seuil fixé à l'entrée de l'étape.

### E9 — Ancrage institutionnel (2028)

**Objectif** : donner au projet une gouvernance qui survit à son porteur.

**Livrables** : ASBL de droit congolais et avis juridique (ADR 0023, point 11) ; convention avec l'INS (licence de republication, circuit de relecture, siège d'observateur)
(08 R14) ; conseil scientifique de 5 à 7 membres, dont au moins la moitié en RDC (08 R16) ; convention SNIS/DHIS2
pour le niveau zone de santé ; plus de 100 indicateurs ; export SDMX-CSV ; paquets Python et R ; premier financement
pluriannuel (08 R13), en visant qu'aucun bailleur ne dépasse 40 % en 2030 (08 §3c).

**Règle** : gel des changements de méthode six mois avant les élections attendues fin 2028 (08 R17.6).

**Porte de sortie** : convention INS signée ; conseil scientifique réuni au moins une fois ; financement couvrant
au moins un an d'exploitation.

### E10 — Profondeur et échelle (2029-2030)

**Livrables** : résultats du RGPH-2 (dénombrement annoncé pour juillet 2027) ; niveau territoire (~145) ;
découpages historiques 1960-1966 reconstruits ; banque de tableaux complète ; API v2 ; auto-évaluation selon la
grille ODIN (08 §3c).

**Porte de sortie** : définie à l'entrée de l'étape, après le bilan de E9.

## 4. Démarches externes et ce qu'elles bloquent

```mermaid
flowchart LR
  ENT["ASBL (E9)"] --> INS["Convention INS"]
  INS --> FIN["Tableaux infra-provinciaux,<br/>projections, RGPH-2"]
  ENT --> SNIS["Convention SNIS/DHIS2<br/>(santé de routine)"]
  INS --> ANN["Annuaires INS<br/>en masse"]
  CR["Comité de relecture"] --> SENS["Contenus sensibles"]
  HIST["Historien"] --> PER["Axe des périodes"]
  TRAD["Traducteurs ln, sw, ktu, lua"] --> UI["Interface multilingue"]
  PAY["Workers Paid + domaine<br/>(budget approuvé)"] --> STG["Préproduction"]
  SNIS["Convention SNIS"] --> ZS["Niveau zone de santé"]
```

## 5. Risques qui peuvent arrêter une étape

| Risque | Étape | Parade | Réf. |
|---|---|---|---|
| Ordonnance-loi 26/015 (visa statistique) ou Code du numérique appliqués à un portail de données | E6 | faits cités, pas de « statistique officielle », retrait sur demande, confirmation écrite de l'INS demandée ; avis juridique en E9 | rapport 13 ; ADR 0024 |
| Confusion avec la statistique officielle, conflit avec l'INS | E4, E6 | avertissement permanent, badges, contact INS dès E1 | ADR 0017 ; 06 risque 7 |
| Relecteurs indisponibles | E3, E8 | publier moins, mais relu ; erreurs-tests injectées dans la file | 10 §4.9 ; 12 §4 |
| Instrumentalisation ethnique ou politique | E3, E7 | charte éthique testée en CI | ADR 0016 |
| Licences en cascade (NC, SA, sans redistribution) | E2, E7 | paquets séparés par classe de licence | ADR 0010 |
| Épuisement d'un porteur seul | toutes | entité juridique, relève, documentation complète | 08 §4 |
| Ruptures de version des sources (WOPR, Hansen, CHIRPS) | E2, E7 | drapeau `B`, séries distinctes | 09 §4 |
| Fournisseurs fragiles (HRSL, GHSL, dépôt DHS) | E2 | chaque fichier brut archivé dans R2 | 09 §4 |

## 6. Tenue du plan

- À chaque porte franchie, cocher les critères ici et noter la date ; une porte ne se coche pas sans preuve
  (commande, revue, document).
- Un changement d'ordre ou de périmètre passe par une PR sur ce fichier ; s'il touche l'architecture, par un ADR.
- Les livrables d'une étape deviennent des tickets au moment où elle commence, pas avant.

## Annexe A — Arbitrages entre rapports

1. **Bases** : les ADR 0002, 0006 et 0018 font foi. Bases physiques `catalogue`, `stats`, `histoire`,
   `connaissance` ; noms de bases en français (identifiants de contenu, ADR 0002 point 3) ; `gouvernance` reste une
   base **logique** dans `stats` (ADR 0006). Ne sont pas retenues : une base physique `gouvernance` (rapport 11),
   `territoire` (rapport 04, le référentiel est dans `catalogue`), `history` (rapport 05), `rdcdata-sources`
   (rapport 12).
2. **Clé territoriale** : l'identifiant interne stable (ADR 0005), jamais un P-code (contre 02 §R3).
3. **Instances de relecture** : un seul comité de relecture, éthique et éditorial (rapports 05 Q8 et 07 R8.6),
   constitué avec la recherche de financements ; d'ici là, le porteur relit et les contenus « élevés » ou
   « sévères » attendent (ADR 0023) ; le conseil scientifique (08 R16) vient en E9.
4. **Épidémies au MVP** : catalogue des épisodes seulement (rapport 11) ; l'extraction hebdomadaire des rapports
   de situation (rapport 09) exige la chaîne de relecture de E8 (rapport 10).
5. **Langues au lancement** : français, anglais, lingala et swahili, validés par le porteur, locuteur des quatre
   langues (ADR 0023, point 8).
6. **INS et téléchargement en masse** : sans convention, les données INS restent de classe `unknown` (affichage
   avec « droits réservés », pas d'export en masse) (06 R2) ; le MVP ne redistribue en masse que des sources
   ouvertes (contre l'ordre du rapport 08 §3c).
7. **API v1** : écrite en E0, débit limité dès E5, ouverte avec le site en E6, documentée pour le public en E7,
   ce qui suit le rapport 08 §3c.
8. **Licence de la COD-AB** : tranchée (question 26).
9. **Grille H3** : résolutions 5 à 7 dans D1, 8 et au-delà dans R2 (concilie 02 §R2 et 04 R10).

## Annexe B — Correspondance avec les priorités des rapports

| Rapports 03, 09, 12 | Rapport 11 | Ce plan |
|---|---|---|
| MVP | P0 | E2, E3 (E8 pour ce qui vient d'un PDF) |
| P2 | P1 | E7 |
| P3 | P2 | E9, E10 |
| Plus tard, LIEN | L | lien seulement, ou E10 |

Dans les ADR, « phase 1 » correspond aux étapes E1 à E6 (avant et pendant la mise en ligne) et « phase 2 » à E7.
