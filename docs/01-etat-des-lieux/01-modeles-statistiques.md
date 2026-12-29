# 01 — Modèles de données statistiques et institutions de référence

> Mission 01 de l'état des lieux de rdcdata.org — rédigé le 2026-12-28.
> Convention de ce document : **[doc]** = confirmé par la documentation officielle (URL citée) ;
> **[réponse API]** = observé dans une réponse réelle d'une API officielle (une seule requête de métadonnées) ;
> **[secondaire]** = source non officielle (bibliothèque cliente, agrégateur), à confirmer ;
> **[déduit]** = déduction ou proposition de l'auteur, non vérifiée.

---

## 1. Résumé

1. Les quatre références convergent sur un même noyau : **une observation = une valeur repérée par un ensemble de dimensions** (indicateur/variable, territoire, période, catégories de classification), **plus des attributs** (unité, statut, note) et **un rattachement à une source et à une version de diffusion**.
2. **IBGE/SIDRA** apporte la hiérarchie éditoriale *Pesquisa → Agregado → Variáveis × Classificações/Categorias × Níveis territoriais × Períodos*, des identifiants numériques stables et une API de requête compacte. La documentation officielle de l'API est **inaccessible** en lecture automatisée (défi anti-robot Cloudflare) ; seule une réponse de métadonnées réelle a été observée.
3. **SDMX 3.0** fournit le vocabulaire rigoureux : DSD (dimensions, dimension temporelle, mesures, attributs avec niveau de rattachement), codelists, concept schemes, dataflows, `OBS_STATUS`, et des guides sur les **millésimes** (2025). On reprend les concepts, pas les formats XML ni le registre.
4. **OWID** apporte la méthode « métadonnées en tant que code » : étapes *snapshot → meadow → garden → grapher*, URI versionnées par date, YAML de métadonnées et des champs d'origine (`producer`, `citation_full`, `date_accessed`…) directement réutilisables.
5. **DCAT 3 / schema.org Dataset / Frictionless** servent à **exporter** le catalogue (moteurs de recherche, portails tiers, téléchargements auto-décrits) et ne remplacent pas le modèle interne.
6. **INSEE** (cubes SDMX + catalogue DCAT + colonnes `OBS_STATUS`/`CONF_STATUS`) et **ONS** (*dataset → edition → version*) montrent la version moderne de ce que fait l'IBGE.
7. **Livrable** (§3) : un modèle relationnel compatible D1 (catalogue + tables d'observations par thème), un format YAML déclaratif et l'exemple COD-PS 2020 province × sexe × âge.
8. **Constat important sur les données réelles** : dans la COD-PS 2020 ADM1, la somme des tranches d'âge **ne correspond à aucun total publié**, avec un écart de 6,97 % sur un total par sexe et de 1,61 % sur le total général. Le modèle doit donc stocker les totaux tels que publiés, sans les recalculer, et signaler l'incohérence.

---

## 2. Constats détaillés

### 2.1 IBGE — SIDRA et API de services de données

#### 2.1.1 Accès à la documentation

- Les pages `https://servicodados.ibge.gov.br/api/docs/agregados?versao=3`, `…/api/docs/localidades`, `…/api/docs/malhas?versao=3`, `https://sidra.ibge.gov.br/`, `https://apisidra.ibge.gov.br/home/ajuda`, `https://www.ibge.gov.br/...` et `https://metadados.ibge.gov.br/` renvoient **HTTP 403 avec une page « Just a moment… / Enable JavaScript and cookies »** (défi Cloudflare). Elles n'ont **pas** été contournées. Les points ci-dessous combinent donc une réponse d'API réelle, des sources secondaires et des pages de l'IBGE vues seulement par extraits du moteur de recherche.
- Les **points d'accès de données** eux-mêmes (`/api/v3/...`) répondent normalement. Une seule requête de métadonnées a été faite, plus une requête au calendrier (voir 2.1.5).

#### 2.1.2 Le modèle Pesquisa → Agregado → Variáveis → Classificações/Categorias → Níveis → Períodos

**[réponse API]** `GET https://servicodados.ibge.gov.br/api/v3/agregados/6579/metadados` renvoie (intégralement) :

```json
{"id":6579,"nome":"População residente estimada","URL":"https://sidra.ibge.gov.br/tabela/6579",
 "pesquisa":"Estimativas de População","assunto":"Geral",
 "periodicidade":{"frequencia":"anual","inicio":2001,"fim":2026},
 "nivelTerritorial":{"Administrativo":["N1","N2","N6","N3"],"Especial":[],"IBGE":[]},
 "variaveis":[{"id":9324,"nome":"População residente estimada","unidade":"Pessoas","sumarizacao":["nivelTerritorial"]}],
 "classificacoes":[]}
```

Ce qu'on en tire :
- **Agregado** (= « tableau » SIDRA) : identifiant **entier stable** (`6579`), un nom, une URL publique (`/tabela/6579`), rattaché à une **pesquisa** (opération statistique) et à un **assunto** (thème).
- **Periodicidade** : fréquence + première et dernière période disponibles.
- **nivelTerritorial** : trois familles de niveaux, `Administrativo` (N1 Brésil, N2 Grande Região, N3 UF, N6 Município…), `Especial` et `IBGE` (niveaux statistiques propres à l'IBGE). Le sens N1/N2/N3/N6/N7 vient de sources **[secondaire]** : https://www.firecrawl.dev/alexandria/agents/providers/servicodados-ibge-gov-br et les extraits de recherche.
- **variaveis** : identifiant entier **global** (le même id de variable sert dans plusieurs tableaux, par exemple 93 « População residente » est cité pour le tableau 4709 **[secondaire]**), une **unidade** et une **sumarizacao** qui liste les axes sur lesquels la variable est **additive** (ici `nivelTerritorial`). C'est une propriété clé à reprendre.
- **classificacoes** : vide ici. Dans les tableaux ventilés, chaque classification (par exemple « Sexo », « Grupo de idade ») porte des **categorias** avec id, nom et éventuellement unité et niveau hiérarchique. **[déduit / mémoire, non vérifié]** : la page de doc n'a pas pu être lue.

**Points d'accès** de l'API agregados v3. **[secondaire]** : client Elixir `ex_ibge` (https://ex-ibge.hexdocs.pm/ExIbge.Aggregate.html) et fiche Firecrawl ci-dessus, qui renvoient aux sections nommées de la doc officielle (`agregadosGet`, `agregadosAgregadoMetadadosGet`…).

| Usage | Chemin | Paramètres |
|---|---|---|
| Catalogue des tableaux, groupés par pesquisa | `/api/v3/agregados` | filtres `periodo` (ex. `P5[202001]`), `assunto` (ex. `70`), `classificacao` (ex. `12896`), `periodicidade` (ex. `P5`), `nivel` (ex. `N6`) |
| Métadonnées d'un tableau | `/api/v3/agregados/{id}/metadados` | — |
| Périodes disponibles | `/api/v3/agregados/{id}/periodos` | — |
| Localités disponibles à un niveau | `/api/v3/agregados/{id}/localidades/{nivel}` | `N6`, ou `N7\|N6` |
| Valeurs | `/api/v3/agregados/{id}/periodos/{periodos}/variaveis/{variaveis}?localidades=…&classificacao=…&view=…` | `periodos` : `-6` (les 6 dernières), `201701-201706`, `2020,2022`, `all` ; `variaveis` : `214`, `all`, `allxp` ; `localidades` : `BR`, `N6[3304557]`, `N3[all]` ; `classificacao` : `226[4844]` ; `view` : `OLAP` ou `flat` |

Exemple d'appel **[secondaire]** : population estimée d'une municipalité sur les 3 dernières années :
`https://servicodados.ibge.gov.br/api/v3/agregados/6579/periodos/-3/variaveis/9324?localidades=N6[3304557]`

Forme de réponse des valeurs, **[déduit / mémoire, non vérifié — doc inaccessible]**, donnée à titre d'illustration :

```json
[{"id":"9324","variavel":"População residente estimada","unidade":"Pessoas",
  "resultados":[{"classificacoes":[],
    "series":[{"localidade":{"id":"3304557","nivel":{"id":"N6","nome":"Município"},"nome":"Rio de Janeiro (RJ)"},
               "serie":{"2024":"…","2025":"…"}}]}]}]
```

À retenir : chaque `resultado` correspond à une **combinaison de catégories**, et chaque `serie` à une localité, avec un dictionnaire *période → valeur sous forme de chaîne*. C'est exactement la notion SDMX de **série** (clé de dimensions) portant des **observations** temporelles.

**Valeurs spéciales.** La fiche Firecrawl **[secondaire]** indique que les valeurs sont des chaînes et que `...`, `-` et `X` sont les marqueurs SIDRA d'indisponibilité. Les conventions de l'IBGE, d'après l'*Anuário Estatístico do Brasil* (https://biblioteca.ibge.gov.br/visualizacao/periodicos/20/aeb_2020.pdf et aeb_2018.pdf), sont connues seulement **par extraits du moteur de recherche, PDF non lu** :
- `-` : zéro absolu, non issu d'un arrondi ;
- `..` : sans objet (*não se aplica*) ;
- `...` : non disponible ;
- `X` : omis pour éviter d'identifier un répondant ;
- `0` / `0,0` : zéro issu d'un arrondi.

→ Ces quatre cas correspondent directement aux codes SDMX (§2.2.4). rdcdata doit pouvoir les représenter.

#### 2.1.3 API localidades et malhas

**[secondaire]**, fiche Firecrawl ci-dessus :
- `/api/v1/localidades/{nivel}` avec les niveaux `regioes`, `estados`, `mesorregioes`, `microrregioes`, `regioes-intermediarias`, `regioes-imediatas`, `regioes-metropolitanas`, `municipios`, `distritos`, `subdistritos`. Les listes peuvent être bornées à un parent (par exemple les municípios de l'estado 35). `/api/v1/localidades/{nivel}/{id|id}` renvoie **toute la hiérarchie des parents**.
- `/api/v4/malhas/{nivel}/{id}` : contours en **GeoJSON**, en trois qualités de simplification (`minima | intermediaria | maxima`), avec une option de subdivision interne (`intrarregiao`). `/metadados` fournit le centroïde, l'emprise et la superficie.

→ Leçon pour rdcdata : séparer **référentiel territorial (codes et hiérarchie)**, **géométries (plusieurs niveaux de simplification, servies séparément)** et **données**. Cela correspond à D1 (référentiel), R2 (GeoJSON/PMTiles simplifiés) et D1 thématiques (valeurs).

#### 2.1.4 Gestion des changements de division territoriale

Les pages de l'IBGE n'ont été vues que par extraits du moteur de recherche (pages 403 en accès direct) :
- La **Divisão Territorial Brasileira (DTB)** publie **chaque année** la liste officielle des subdistritos, distritos et municípios avec leurs **géocodes et leur hiérarchie**. L'IBGE indique qu'avec ces listes annuelles « il est possible de suivre la création et la suppression de municípios dans le temps ». Source : https://www.ibge.gov.br/geociencias/organizacao-do-territorio/divisao-regional/23701-divisao-territorial-brasileira.html
- Chaque édition contient un fichier des **unités nouvelles et éteintes** par rapport à l'édition précédente (exemple cité : « DISTRITOS-SUBDISTRITOS_NOVOS_E_EXTINTOS_2025 »). L'édition 2025 compte 5 569 municípios, sans changement depuis 2024 ; 2024 a vu la création de Boa Esperança do Norte (MT), « première modification depuis 2013 ». Source : https://agenciadenoticias.ibge.gov.br/pt/agencia-noticias/46255-ibge-atualiza-dados-geograficos-de-estados-e-municipios-brasileiros-para-o-ano-de-2025.html (403 en accès direct, vu par extrait)
- **Code stable** : le code IBGE à 7 chiffres d'une municipalité n'est pas réattribué. Une municipalité créée reçoit un nouveau code ; les tableaux SIDRA ne contiennent que les unités qui existaient à la période de référence. **[déduit, non vérifié]**
- Les tables de comparabilité dans le temps (« áreas mínimas comparáveis ») sont, à notre connaissance, un produit de l'**IPEA** et non de l'IBGE. **[non vérifié]**

→ Pour la RDC, le cas majeur est le **découpage de 2015** : passage de 11 à 26 provinces, prévu par la Constitution de 2006. **[connaissance générale, à sourcer par la mission territoire/histoire]** Le modèle doit gérer : des unités datées (validité), des événements (scission, fusion, renommage), plusieurs systèmes de codes (anciens et nouveaux P-codes, ISO 3166-2, codes INS) et des correspondances pondérées pour harmoniser des séries longues.

#### 2.1.5 Calendrier de diffusion

**[réponse API]** `GET https://servicodados.ibge.gov.br/api/v3/calendario/` renvoie un objet paginé (`count` = 2454, `page`, `totalPages`, `items`). Chaque élément contient : `id`, `titulo`, `descricao`, `data_divulgacao` (`"23/03/2027 12:00:00"`), `tipo_id`/`tipo` (ex. « Divulgação de Indicadores »), `produto_id`, `nome_produto`, `alias_produto`, `ano_referencia_inicio`, `mes_referencia_inicio`, `ano_referencia_fim`, `mes_referencia_fim`, `link`.
→ À reprendre tel quel : une diffusion **planifiée** est liée à un produit (opération) et à une **période de référence**. Le flux est filtrable par produit et par fenêtre de dates **[secondaire]**.

#### 2.1.6 Métadonnées méthodologiques

`metadados.ibge.gov.br` (fiches d'opérations statistiques) est inaccessible (403). On sait seulement que `pesquisa` est un champ texte dans les métadonnées d'agregado **[réponse API]** et que l'API catalogue groupe les agregados par pesquisa **[secondaire]**.
→ rdcdata doit faire de l'**opération statistique** une entité à part entière, avec sa méthodologie, et non une simple chaîne de caractères.

### 2.2 SDMX 3.0 — modèle d'information

Sources lues :
- page des standards https://sdmx.org/standards-2/ : SDMX 3.0 publié en **septembre 2021**, SDMX 3.1 en **mai 2025** ;
- Section 2 « Information Model » 3.0 (PDF de 163 pages, extrait en texte) : https://sdmx.org/wp-content/uploads/SDMx_3-0-0_SECTION_2_FINAL-1_0.pdf

#### 2.2.1 Structure de définition des données (DSD)

**[doc]** Section 2, §5.3.2 :
- Une `DataStructureDefinition` définit les `Dimensions`, la `TimeDimension`, les `DataAttributes` et les `Measures`, avec leurs `Representations`. Un `Dataflow` a **au plus une** DSD. Le Dataflow peut porter des **contraintes** (sous-ensemble des codes utilisés).
- Le `DimensionDescriptor` regroupe toutes les dimensions qui forment **la clé complète d'une observation**. **Une seule** `TimeDimension` au maximum ; elle « doit contenir une représentation valide du temps et ne peut pas être codée ».
- **Une ou plusieurs `Measures`** sous le `MeasureDescriptor`, chacune avec `minOccurs`/`maxOccurs` (valeurs multiples possibles) et `usage` (`mandatory`/`optional`). Les mesures multiples remplacent l'ancien couple « Primary Measure / Measure Dimension » de la version 2.1 (historique des changements, §0).
- Les `DataAttributes` ont un `usage` (obligatoire ou facultatif) et sont rattachés par une `AttributeRelationship` à **tout le jeu** (`DataflowRelationship`), à **une ou plusieurs dimensions** (`DimensionRelationship`, c'est-à-dire la série), à un **groupe** (`GroupRelationship`) ou à **l'observation** (`ObservationRelationship`). Une `MeasureRelationship` précise à quelles mesures l'attribut s'applique.
- Chaque composant tire son sens d'un `Concept` (`conceptIdentity`) d'un **Concept Scheme**. La représentation vient du concept (`coreRepresentation`) sauf redéfinition locale. Les rôles standard sont décrits dans le guide « Concept Roles ».

#### 2.2.2 Listes de codes et territoire

**[doc]** §4.3–4.4 et historique des changements de la 3.0 :
- `Codelist` avec **extension de codelist** et codelists géospatiales `GeographicCodelist` (codes avec géométrie, `GeoFeatureSetCode`) et `GeoGridCodelist` (grilles).
- `ValueList` : liste énumérée non codée.
- La 3.0 remplace le *Hierarchical Codelist* par `Hierarchy` + `HierarchyAssociation`, et le *Structure Set* par des `StructureMap`/`RepresentationMap`. Ce sont des outils de **correspondance entre nomenclatures**, directement utiles pour les tranches d'âge et les découpages territoriaux.
- La 3.0 prend en charge les **microdonnées** et les **métadonnées de référence rattachées aux données** (MSD simplifiée, `Metadataflow`).

#### 2.2.3 Versionnage et millésimes

- **[doc]** Seuls les `MaintainableArtefacts` (codelists, DSD, dataflows…) sont versionnés, avec `version` et `validFrom`/`validTo`. Les règles détaillées sont dans la Section 6 « Technical Notes » §4.3 (non lue).
- **[doc]** *Guidelines for modelling vintages in SDMX* v1.0 (27/06/2025) : https://sdmx.org/wp-content/uploads/GUIDELINES_FOR_WORKING_WITH_VINTAGES_IN_SDMx_version_1_0.docx. Un *vintage* est « un ensemble de données publié à un moment donné ». Capacités demandées :
  - obtenir l'état des données à une date donnée ;
  - comparer des millésimes ;
  - obtenir l'état des structures à une date donnée ;
  - relier chaque millésime à son dataflow parent ;
  - masquer les dataflows de millésime dans la liste ordinaire.

  Pratiques citées :
  - un dataflow par millésime (FMI, WEO) ;
  - une **dimension `EDITION`** (ISTAT) ;
  - des champs techniques `validFromDate`/`validToDate` hors DSD, interrogés avec `includeHistory`/`asOf` dans l'API REST (BCE).

#### 2.2.4 OBS_STATUS (drapeaux de qualité)

**[doc]** *Possible Ways of Implementing the Observation Status Concept* v2.0 (mai 2019) : https://sdmx.org/wp-content/uploads/OBS_STATUS_Implementation_2_0.docx

**Hiérarchie** des codes (du plus prioritaire au moins prioritaire) :

| Code | Signification |
|---|---|
| B | rupture de série |
| O | manquant |
| M | manquant, la donnée ne peut pas exister |
| L | manquant, la donnée existe mais n'a pas été collectée |
| H | manquant, jour férié ou week-end |
| Q | manquant, supprimé |
| J | dérogation |
| S | grève ou autre événement spécial |
| D | définition différente |
| K | donnée incluse dans une autre catégorie |
| W | inclut des données d'une autre catégorie |
| I | imputé |
| F | prévision |
| E | estimé |
| P | provisoire |
| N | non significatif |
| U | faible fiabilité |
| V | non validé |
| G | expérimental |
| A | normal |

- **Un seul drapeau par valeur** : prendre le code le plus prioritaire de la hiérarchie.
- **Plusieurs drapeaux** : l'approche recommandée est la « duplication » (`OBS_STATUS`, `OBS_STATUS_1`, … triés selon la hiérarchie). L'approche « décomposition » (`OBS_MAIN` + booléens) est acceptable. La liste de combinaisons est « fortement déconseillée ».
- `CONF_STATUS` (confidentialité) est un concept distinct : https://sdmx.org/wp-content/uploads/Guidelines_on_Confidentiality_and_Embargo.docx (non lu).

#### 2.2.5 Guides de contenu utiles

**[doc]** Les guides suivants sont listés sur https://sdmx.org/guidelines/ :
- codelists transversales et leur guide de gestion (v4.0, février 2025) ;
- Glossaire v2.1 ;
- « Representing Methodological Changes in DSDs » ;
- Versioning ;
- Hierarchies (septembre 2025) ;
- Vintages (octobre 2025) ;
- Units of Measure (novembre 2025) ;
- Annotations.

Les codes standard (`_T` pour total, `_Z` pour sans objet, `F`/`M` pour le sexe, `Y0T4` pour les âges) proviennent des codelists transversales. Ils n'ont **pas été relus ici**, à vérifier dans `SDMx_Guidelines_for_CDCL-1.docx`. Le format `Y35T39` est confirmé par l'INSEE (§2.5).

#### 2.2.6 Ce qu'il faut reprendre, et ce qu'il faut laisser

- **Reprendre** :
  - la séparation dimension / mesure / attribut ;
  - le **niveau de rattachement des attributs** (jeu, série, observation) ;
  - les concepts et les codelists **versionnées** ;
  - le Dataflow ≈ Agregado ;
  - la clé de série ;
  - `OBS_STATUS` + `CONF_STATUS` ;
  - les correspondances entre nomenclatures (StructureMap, Hierarchy) ;
  - la logique des millésimes ;
  - les codes `_T`/`_Z`.
- **Ne pas reprendre (pour l'instant)** : SDMX-ML, le registre, les ProvisionAgreements, la MSD complète, la VTL. Un **export SDMX-CSV** pourra être ajouté plus tard à partir du même modèle, parce que les concepts correspondent un pour un. **[déduit]**

### 2.3 Our World in Data — ETL et modèle grapher

#### 2.3.1 Étapes et URI

**[doc]** https://docs.owid.io/projects/etl/architecture/workflow/ et https://docs.owid.io/projects/etl/architecture/design/uri/
- **snapshot** : copie du fichier amont « pour qu'il reste disponible même si le producteur le retire ou le modifie ». À côté, un fichier `.dvc` contient `meta.origin` (titre, producteur, `citation_full`, `url_main`, `date_published`, `date_accessed`, licence) et `outs` (md5, taille, chemin). URI : `snapshot://<namespace>/<version>/<fichier>`, par exemple `snapshot://ember/2023-02-20/yearly_electricity.csv`.
- **meadow** : snapshot converti en `Dataset` de `Table`s au format commun. Ne dépend **que** d'un snapshot. Exemple : `data://meadow/un/2024-07-12/un_wpp`.
- **garden** : curation (valeurs aberrantes, harmonisation des noms de pays, enrichissement des métadonnées) avec un YAML de métadonnées. Peut dépendre d'autres étapes garden.
- **grapher** : adaptation minimale au format de la base MySQL de publication. Un pas `grapher://` fait l'insertion.
- **viz/export** : `viz://chart/…`, `export://github/…`, `export://s3/…` (la doc précise que les envois se font vers **R2**).
- **Version** = date de téléchargement `YYYY-mm-dd`. **Namespace** = nom de la source (`un`) ou du thème (`health`).
- **DAG** déclaratif en YAML (`dag/*.yml`, inclus depuis `dag/main.yml`, clé `steps:` → liste des dépendances) : https://docs.owid.io/projects/etl/architecture/design/dag/

#### 2.3.2 Format commun

**[doc]** https://docs.owid.io/projects/etl/architecture/design/common-format/ : Catalogue → Dataset → Tables → clé primaire + Indicators. Une Table est stockée en Feather ou Parquet avec un `<short_name>.meta.json` et `primary_key: ["country","year"]`. Format « adapté de Frictionless DataPackage ». `short_name` : minuscules, chiffres et `_`, commençant par une lettre.

#### 2.3.3 Métadonnées

**[doc]** https://docs.owid.io/projects/etl/architecture/metadata/reference/
- **Origin** :
  - obligatoires : `producer`, `title`, `citation_full`, `date_published`, `date_accessed`, `url_main`, `url_download` (si elle existe), `license.name`/`license.url` ;
  - recommandés : `description`, `description_snapshot`, `version_producer`, `attribution_short` ; facultatif : `title_snapshot`.
- **Indicator** :
  - obligatoires : `title`, `unit`, `short_unit`, `description_short`, `description_processing` (si applicable), `processing_level` (`minor` = renommage ou multiplication par une constante ; `major` = agrégation, ratio, concaténation…), `display.name` ;
  - recommandés : `description_key`, `description_from_producer` ;
  - `presentation` (`title_public`, `attribution_short`, `faqs`, `topic_tags`, `grapher_config`) ;
  - `origins` (propagées automatiquement) ;
  - `annotations` (notes par entité ou par période).
- **Dataset** : `title`, `description`, `owners`, `update_period_days`, `non_redistributable`, `changelog`.
- **Licence** : par défaut CC BY 4.0 pour un indicateur `major` ; un indicateur `minor` prend la licence **la plus stricte** de ses origines.

**[doc]** YAML (https://docs.owid.io/projects/etl/architecture/metadata/structuring-yaml/) :
- sections `dataset` / `tables` / `variables` ;
- `definitions.common` pour les valeurs par défaut ;
- ancres YAML et références `{definitions.key}` ;
- **gabarits Jinja par dimension** (`<% if … %>`, `<< var >>`) pour générer les textes d'indicateurs multidimensionnels ;
- fichier `shared.meta.yml`.

#### 2.3.4 Base grapher

**[doc]** https://github.com/owid/owid-grapher/blob/master/db/docs/README.md, `variables.yml`, `entities.yml`
- Les **variables** sont des séries indexées par **temps × entité**. Les valeurs sont stockées **hors base, en JSON**.
- Les **entities** (`id`, `code`, `name`, `validated`) sont surtout des pays ou des régions, mais peuvent être « n'importe quoi ».
- `variables` contient notamment :
  - `catalogPath` (chemin ETL), `shortName`, `dimensions` (JSON), `processingLevel` ;
  - `descriptionShort`/`descriptionKey`/`descriptionFromProducer`/`descriptionProcessing` ;
  - `license`, `type`, `sort`, `originalMetadata` ;
  - `dataChecksum`/`metadataChecksum` (détection des changements) ;
  - `annotations` (texte, entités, temps).

#### 2.3.5 Ce qui est réutilisable

- la **chaîne d'étapes versionnées par date**, avec un **instantané immuable** dans R2 ;
- les **URI d'étapes** et le **DAG en YAML** ;
- le **YAML de métadonnées à côté du code** ;
- le bloc `origin` (presque tel quel) ;
- `processing_level` ;
- les sommes de contrôle pour ne republier que ce qui a changé ;
- les annotations temps × entité.

**Limites d'OWID pour rdcdata** : le modèle grapher est **plat** (entité × année). Les dimensions multiples (sexe × âge) y sont « aplaties » en plusieurs variables (`dimensions` JSON). Il n'existe pas de vrai référentiel territorial multi-niveaux daté. → Il faut garder la **richesse dimensionnelle de SIDRA/SDMX** pour les données, et la **discipline OWID** pour le pipeline et les métadonnées. **[déduit]**

### 2.4 Standards de métadonnées de catalogue

**DCAT 3** — Recommandation du W3C du **22 août 2024**, rétrocompatible avec DCAT 2 **[doc]** https://www.w3.org/TR/vocab-dcat-3/
- **Classes** : `dcat:Catalog`, `dcat:Resource`, `dcat:Dataset`, `dcat:Distribution`, `dcat:DataService`, `dcat:DatasetSeries` (nouvelle), `dcat:CatalogRecord`.
- **Propriétés clés** :
  - `dcterms:title`, `dcterms:description`, `dcat:keyword`, `dcat:theme` ;
  - `dcterms:temporal`, `dcterms:spatial`, `dcat:temporalResolution`, `dcat:spatialResolutionInMeters` ;
  - `dcterms:license`, `dcterms:publisher`, `dcat:contactPoint` ;
  - `dcat:distribution`, `dcat:downloadURL`, `dcat:accessURL`, `dcat:mediaType`, `dcterms:conformsTo` ;
  - `dcterms:issued`, `dcterms:modified`, `dcterms:accrualPeriodicity`, `prov:wasGeneratedBy`.
- **Séries** : `dcat:DatasetSeries` (« collection de jeux publiés séparément mais partageant des caractéristiques »), `dcat:inSeries` (⊂ `dcterms:isPartOf`), `dcat:first`/`last`/`prev`/`next`. Attention : selon la doc, `prev` « ne désigne pas une version précédente ».
- **Versions** : `dcat:version`, `dcat:hasVersion`, `dcat:previousVersion`, `dcat:hasCurrentVersion`, `adms:versionNotes` (« description des changements depuis la version précédente »).
- **Divers** : `spdx:checksum` ; relations qualifiées `dcat:Relationship` + `dcat:hadRole`. La qualité est déléguée au vocabulaire DQV (non lu).

**DCAT-AP 3.0** — Recommandation SEMIC du 14/06/2024 **[doc]** https://semiceu.github.io/DCAT-AP/releases/3.0.0/
- Dataset : `title` et `description` obligatoires. Distribution : `accessURL` obligatoire.
- Vocabulaires contrôlés : types de médias IANA, thèmes UE, types de fichiers, fréquences (EU Frequency NAL), langues, licences.
- C'est un profil européen : pour la RDC, on peut s'en inspirer sans y être obligé. Le profil StatDCAT-AP n'a pas été lu.

**schema.org Dataset / Google** **[doc]** https://developers.google.com/search/docs/appearance/structured-data/dataset
- `name` est obligatoire ; `description` aussi, **entre 50 et 5 000 caractères**.
- Recommandés : `alternateName`, `creator`, `citation`, `funder`, `hasPart`/`isPartOf`, `identifier`, `isAccessibleForFree`, `keywords`, `license`, `measurementTechnique`, `sameAs`, `spatialCoverage`, `temporalCoverage` (ISO 8601 : `"2008"`, `"1950-01-01/2013-12-18"`, `"2013-12-19/.."`), `variableMeasured`, `version`, `url`, `includedInDataCatalog`, `distribution` (`DataDownload`, avec `contentUrl` obligatoire et `encodingFormat`).
- JSON-LD préféré. Google comprend aussi DCAT. Dataset Search n'utilise que les 5 000 premiers caractères. Un sitemap est recommandé.
- **[doc]** https://schema.org/Dataset : `variableMeasured` accepte `Property`, `PropertyValue`, `StatisticalVariable` ou `Text`.

**Frictionless Data Package v2 / Table Schema v2** **[doc]**
- https://datapackage.org/standard/data-package/ : `resources` est obligatoire ; `name`, `id`, `licenses` et `profile` sont recommandés (*should*) ; autres champs : `title`, `description`, `version` (SemVer conseillé), `created`, `keywords`, `contributors`, `sources`.
- https://datapackage.org/standard/table-schema/ : champs (`name`, `type`, `format`, `constraints`, `categories`, `categoriesOrdered`), `primaryKey`, `uniqueKeys`, `foreignKeys`. **`missingValues` peut porter des libellés** (`{"value":"-99","label":"REFUSED"}`), ce qui permet de **transcrire `...`, `..`, `X`** dans les fichiers téléchargés.

**CSVW** — Recommandation du W3C du 17/12/2015 **[doc]** https://www.w3.org/TR/tabular-metadata/
- Métadonnées JSON (`@context`, `url`, `tableSchema.columns` avec `name`, `titles` multilingues, `datatype`, `null`, `propertyUrl`, `valueUrl`, colonnes virtuelles, `primaryKey`, `foreignKeys`, `dialect`).
- Google indique que le balisage CSVW est **en bêta**.
- Redondant avec Frictionless : on n'en choisit qu'un des deux pour les téléchargements. **[déduit]**

**DDI** **[doc]**
- DDI-Codebook 2.6 (15/04/2026, courant) documente **une étude, ses fichiers, ses variables et ses questions** : https://ddialliance.org/ddi-codebook
- DDI-Lifecycle 3.3 (15/04/2020) couvre tout le cycle de vie : https://ddialliance.org/ddi-lifecycle
- La suite DDI est reconnue comme ISO/PAS 25955:2026 : https://ddialliance.org/
- Pertinent seulement si rdcdata héberge un jour des **microdonnées** (EDS/DHS, MICS, enquêtes 1-2-3). Dans ce cas, renvoyer vers les catalogues spécialisés et ne stocker que la fiche d'étude. **[déduit]**

### 2.5 Instituts modernes de comparaison

**INSEE (France)** **[doc]**
- Article méthodologique : https://insee.fr/fr/information/8203036. Les jeux de données sont des **cubes** dont les composants sont des **mesures**, des **dimensions** (dont la période et le niveau géographique) et des **attributs** (unité, facteur d'échelle, statut provisoire ou définitif).
- Les colonnes contiennent des codes de variables (`AGE`) et les cellules des codes de modalités (`Y35T39`). Les libellés sont dans un dictionnaire de codes.
- Les métadonnées de structure suivent **SDMX/Data Cube (DSD)** ; celles de catalogage suivent **DCAT** (thème, millésime, maille géographique, source).
- API Melodi : `…/DATA/DS_TICM?MESURE=EQUIP_INT&SEXE='F'&ANNEE=2022` (exemple simplifié tiré de la doc) ; l'API « ne fait que restituer les données ».
- https://www.insee.fr/fr/information/8184173 : chaque fiche a trois onglets (Informations, Variables, Accès) ; un explorateur produit des exports CSV ou Parquet ; **les valeurs vides sont expliquées par les colonnes `OBS_STATUS` et `CONF_STATUS`** ; Melodi est accessible sans souscription, **limité à 30 requêtes par minute**.
- https://www.insee.fr/fr/information/8184146 : l'« API données locales » est fermée depuis le 1/12/2026, remplacée par Melodi ; l'API BDM suit SDMX 2.1.

**ONS (Royaume-Uni)** **[doc]**
- https://developer.ons.gov.uk/ : API `https://api.beta.ons.gov.uk/v1`, ouverte et sans clé, en bêta.
- Hiérarchie **Dataset → Edition → Version** : l'édition est un sous-ensemble (par exemple une période) ; la version est une instance à un moment donné (corrections, révisions).
- https://developer.ons.gov.uk/dataset/ : `/datasets/{id}/editions/{edition}/versions/{version}/dimensions/{dimension}/options`, `/metadata`.
- https://developer.ons.gov.uk/observations/ : `…/observations?time=Oct-11&geography=K02000001&aggregate=cpih1dim1A0` (une option par dimension, un joker autorisé) ; la réponse contient des liens vers les **code lists** de chaque dimension et `unit_of_measure`.

**Stats SA (Afrique du Sud)**
- SuperWEB2 (client SuperSTAR) pour les tableaux croisés en ligne. Aucune API publique de Stats SA n'est documentée. La doc de l'éditeur WingArc décrit une API REST optionnelle avec clé. **[secondaire]**, d'après les résultats de recherche ; les pages statssa.gov.za sont revenues vides.

| Concept | IBGE/SIDRA | SDMX 3.0 | OWID | INSEE | ONS | DCAT | **rdcdata (proposé)** |
|---|---|---|---|---|---|---|---|
| Opération / série | pesquisa | (CategoryScheme) | namespace | source/opération | — | DatasetSeries | `operation` |
| Tableau | agregado | Dataflow (+DSD) | Dataset/Table | jeu DS_ (cube) | dataset | Dataset | `agregat` |
| Mesure | variável | Measure | indicator | mesure | — | variableMeasured¹ | `variable` |
| Ventilation | classificação / categoria | Dimension + Codelist / Code | dimensions (aplaties) | dimension / modalité | dimension / option | — | `classification` / `nomenclature` / `categorie` |
| Territoire | nível / localidade | Dimension géo (GeographicCodelist) | entity | GEO | geography | spatial | `niveau_territorial` / `unite_territoriale` |
| Temps | período | TimeDimension | year | période | time | temporal | `periode` |
| Révision | (non documenté) | vintage / validFrom | version = date | millésime | edition / version | version | `diffusion` |
| Qualité | `-` `..` `...` `X` | OBS_STATUS, CONF_STATUS | annotations | OBS_STATUS, CONF_STATUS | — | (DQV) | `statut`, `drapeaux`, `conf` |
| Provenance | — | DataProvider | origin + snapshot | source | — | prov | `source` + `instantane` |

¹ schema.org.

---

## 3. Recommandations pour rdcdata.org

### R1. Adopter un modèle « SIDRA par la forme, SDMX par la rigueur, OWID par le pipeline »

- **SIDRA** pour l'expérience et les identifiants : un **agrégat** = un tableau avec un identifiant entier stable et une URL `/tableau/{id}`, interrogeable par variable × territoire × période × catégories (§2.1.2).
- **SDMX** pour la sémantique : dimensions, attributs à niveau de rattachement, codelists versionnées, `OBS_STATUS`, millésimes (§2.2).
- **OWID** pour la production : instantané immuable, puis étapes versionnées par date, puis YAML de métadonnées à côté du code (§2.3).

### R2. Modèle de données (entités, clés, cardinalités)

Il y a deux couches **[déduit / proposition]** :
- **une base D1 `catalogue`** (petite, lue partout) ;
- **des bases D1 thématiques** (`population`, `sante`, `economie`, `education`, `histoire`…) qui contiennent `serie` + `observation`, à cause de la limite de 10 Go par base.

D1 ne fait **pas de jointure entre bases**. **[à valider par la mission Cloudflare]** Les petits référentiels nécessaires aux requêtes (catégories, unités territoriales) sont donc **copiés par l'ETL** dans chaque base thématique, ou bien les jointures sont faites dans le Worker.

```
                  ┌──────────────┐ 1   N ┌─────────────┐
                  │ organisation ├───────┤   source    │ (= origin OWID)
                  └──────┬───────┘       └──────┬──────┘
                         │1                     │1
                         │N                     │N
                  ┌──────┴───────┐       ┌──────┴──────┐
     theme 1──N   │  operation   │       │ instantane  │ (fichier brut R2, sha256)
       │          │  (pesquisa)  │       └─────────────┘
       │          └──────┬───────┘
       │N                │1
       │                 │N
       │          ┌──────┴───────┐ N   M ┌─────────────┐
       └─────────►│   agregat    ├───────┤  variable   │ via agregat_variable
                  │ (tableau)    │       └─────────────┘ (sumarizacao/additivité)
                  └──┬───┬───┬───┘
        agregat_     │   │   │ N   M ┌────────────────┐ 1   N ┌───────────┐ 1  N ┌───────────┐
        dimension    │   │   └───────┤ classification ├───────┤nomenclature├─────┤ categorie │
        (position)   │   │           └────────────────┘       │(versionnée)│     │(code, parent,
                     │   │                                    └───────────┘      │ ordre, total)
                     │   │1  N ┌────────────┐                                    └───────────┘
                     │   └─────┤ diffusion  │ (millésime : version, date, notes)
                     │         └────────────┘
                     │1  N ┌─────────┐ 1  N ┌──────────────────────────────────────────────┐
                     └─────┤  serie  ├──────┤ observation (serie, territoire, periode)     │
                           │(clé dims)│     │ valeur, valeur_publiee, statut, drapeaux,     │
                           └─────────┘      │ conf, borne_inf/sup, diffusion_id, note_id    │
                                            └───────────────┬──────────────────────────────┘
                                                            │N
                                                            │1
 niveau_territorial 1──N unite_territoriale 1──N identifiant_territorial (schéma, code, validité)
                         (validité, parent)  N──M evenement_territorial (scission/fusion/renommage, poids)
 decoupage (version du découpage) 1──N unite_territoriale
 note 1──N note_lien (cible : agregat | variable | categorie | unite | serie | observation | diffusion)
 calendrier N──1 operation / agregat
```

**Cardinalités essentielles** :

| Relation | Cardinalité | Remarque |
|---|---|---|
| operation → agregat | 1:N | un agrégat peut aussi être sans opération (compilation) |
| agregat ↔ variable | N:M | les variables sont globales et réutilisables, comme `93` à l'IBGE |
| agregat ↔ classification | N:M | ordonné par `position` : c'est la « DSD » de l'agrégat |
| classification → nomenclature | 1:N | versions de la liste de codes (tranches d'âge 2020 ≠ quinquennales) |
| nomenclature → categorie | 1:N | hiérarchique via `parent_code` ; un code `_T` par nomenclature |
| agregat → serie | 1:N | série = agrégat × variable × combinaison de catégories |
| serie → observation | 1:N | clé (serie, unité territoriale, période) |
| agregat → diffusion | 1:N | millésimes ; une seule `courante` |
| unite_territoriale ↔ identifiant | 1:N | anciens P-codes (`CD10`), nouveaux, ISO 3166-2, codes INS… |
| source → instantane | 1:N | une source peut être téléchargée plusieurs fois (révisions) |
| agregat ↔ source | N:M | rôle principal ou complémentaire |

### R3. DDL de référence (SQLite / D1)

Proposition à valider par la mission « schéma/ETL ». Les libellés canoniques sont en français ; les traductions (en, ln, sw) sont dans une table générique, pour pouvoir ajouter des langues sans migration.

```sql
-- ================= Base D1 « catalogue » =================
CREATE TABLE licence (
  id TEXT PRIMARY KEY,                -- identifiant SPDX quand il existe : 'CC-BY-4.0', 'CC-BY-IGO-3.0'
  nom TEXT NOT NULL, url TEXT, redistribuable INTEGER NOT NULL DEFAULT 1
);
CREATE TABLE organisation (
  id TEXT PRIMARY KEY,                -- 'ins-rdc', 'ocha-rdc', 'banque-mondiale'
  nom TEXT NOT NULL, sigle TEXT,
  type TEXT NOT NULL,                 -- ins | ministere | onu | ong | universite | archive | autre
  url TEXT
);
CREATE TABLE theme (
  id TEXT PRIMARY KEY,                -- 'population', 'population.structure'
  parent_id TEXT REFERENCES theme(id),
  ordre INTEGER, libelle TEXT NOT NULL,
  base_d1 TEXT NOT NULL               -- binding de la base thématique des observations
);
CREATE TABLE source (                 -- ≈ origin OWID / publication du producteur
  id TEXT PRIMARY KEY,                -- 'hdx.cod-ps-cod.2020'
  producteur_id TEXT NOT NULL REFERENCES organisation(id),
  diffuseur_id TEXT REFERENCES organisation(id),   -- ex. HDX diffuse une donnée OCHA
  titre TEXT NOT NULL, titre_extrait TEXT, description TEXT,
  citation_complete TEXT NOT NULL, attribution_courte TEXT,
  url_principale TEXT NOT NULL, url_telechargement TEXT,
  date_publication TEXT, version_producteur TEXT,
  licence_id TEXT NOT NULL REFERENCES licence(id),
  type_source TEXT NOT NULL,          -- recensement | enquete | administratif | estimation | projection | modele | compilation | archive_historique
  avertissements TEXT                 -- « caveats » du producteur, recopiés
);
CREATE TABLE instantane (             -- ≈ snapshot OWID ; fichier brut immuable dans R2
  id TEXT PRIMARY KEY,                -- 'snapshot://hdx/2026-12-28/cod_admpop_adm1_2020.csv'
  source_id TEXT NOT NULL REFERENCES source(id),
  url TEXT NOT NULL, cle_r2 TEXT NOT NULL, sha256 TEXT NOT NULL, octets INTEGER,
  type_media TEXT, recupere_le TEXT NOT NULL, last_modified_http TEXT
);
CREATE TABLE operation (              -- ≈ pesquisa IBGE / dcat:DatasetSeries
  id TEXT PRIMARY KEY,                -- 'cod-ps', 'eds-rdc', 'mics', 'wdi'
  titre TEXT NOT NULL, type TEXT,     -- recensement | enquete | registre | estimation | compilation
  producteur_id TEXT REFERENCES organisation(id),
  periodicite TEXT, url_methodologie TEXT, description TEXT
);
CREATE TABLE agregat (                -- ≈ agregado SIDRA / dataflow SDMX / dcat:Dataset
  id INTEGER PRIMARY KEY,             -- stable, jamais réutilisé : /tableau/1001
  code TEXT NOT NULL UNIQUE,          -- slug : 'population-province-sexe-age-codps'
  operation_id TEXT REFERENCES operation(id),
  theme_id TEXT NOT NULL REFERENCES theme(id),
  titre TEXT NOT NULL, description TEXT,
  periodicite TEXT NOT NULL,          -- A | S | Q | M | irregulier | ponctuel
  est_historique INTEGER NOT NULL DEFAULT 0,   -- 1 = « référence historique »
  statut TEXT NOT NULL DEFAULT 'brouillon',    -- brouillon | publie | obsolete
  remplace_par INTEGER REFERENCES agregat(id),
  licence_id TEXT REFERENCES licence(id),      -- licence la plus stricte de ses sources si vide
  niveau_traitement TEXT NOT NULL,             -- mineur | majeur (OWID processing_level)
  description_traitement TEXT,
  version_structure INTEGER NOT NULL DEFAULT 1 -- incrémentée si les dimensions changent
);
CREATE TABLE agregat_source (agregat_id INTEGER REFERENCES agregat(id), source_id TEXT REFERENCES source(id),
  role TEXT NOT NULL DEFAULT 'principale', PRIMARY KEY (agregat_id, source_id));
CREATE TABLE unite_mesure (id TEXT PRIMARY KEY, libelle TEXT NOT NULL, symbole TEXT);
CREATE TABLE variable (               -- globale, réutilisable entre agrégats
  id INTEGER PRIMARY KEY, code TEXT NOT NULL UNIQUE,   -- 'population_residente'
  nom TEXT NOT NULL, definition TEXT,
  unite_id TEXT NOT NULL REFERENCES unite_mesure(id),
  multiplicateur INTEGER NOT NULL DEFAULT 0,           -- puissance de 10 (UNIT_MULT)
  decimales INTEGER,
  type_valeur TEXT NOT NULL,          -- effectif | pourcentage | taux | ratio | indice | montant | texte
  additive_territoire INTEGER NOT NULL,                -- ≈ sumarizacao SIDRA
  additive_categories INTEGER NOT NULL,
  ponderation_variable_id INTEGER REFERENCES variable(id)  -- pour les moyennes pondérées
);
CREATE TABLE agregat_variable (agregat_id INTEGER REFERENCES agregat(id), variable_id INTEGER REFERENCES variable(id),
  ordre INTEGER, decimales INTEGER, PRIMARY KEY (agregat_id, variable_id));
CREATE TABLE classification (         -- concept de dimension : SEXE, AGE, MILIEU, QUINTILE…
  id TEXT PRIMARY KEY, nom TEXT NOT NULL, description TEXT,
  type TEXT NOT NULL                  -- nominale | ordinale | intervalle
);
CREATE TABLE nomenclature (           -- codelist versionnée
  id TEXT PRIMARY KEY,                -- 'AGE.CODPS_2020', 'AGE.QUINQ', 'SEXE.STD'
  classification_id TEXT NOT NULL REFERENCES classification(id),
  version TEXT NOT NULL, valide_depuis TEXT, description TEXT
);
CREATE TABLE categorie (
  nomenclature_id TEXT NOT NULL REFERENCES nomenclature(id),
  code TEXT NOT NULL,                 -- convention SDMX : 'F','M','_T' ; 'Y0T4','Y_GE65'
  libelle TEXT NOT NULL, parent_code TEXT, ordre INTEGER,
  est_total INTEGER NOT NULL DEFAULT 0,
  borne_min REAL, borne_max REAL,     -- pour les intervalles (âge, revenu) ; NULL si inconnu
  PRIMARY KEY (nomenclature_id, code)
);
CREATE TABLE correspondance_categorie (   -- ≈ StructureMap SDMX : quinquennal → grandes tranches
  source_nomenclature TEXT, source_code TEXT, cible_nomenclature TEXT, cible_code TEXT,
  poids REAL NOT NULL DEFAULT 1.0,
  PRIMARY KEY (source_nomenclature, source_code, cible_nomenclature, cible_code)
);
CREATE TABLE agregat_dimension (      -- la « DSD » de l'agrégat
  agregat_id INTEGER NOT NULL REFERENCES agregat(id), position INTEGER NOT NULL,
  classification_id TEXT NOT NULL REFERENCES classification(id),
  nomenclature_id TEXT NOT NULL REFERENCES nomenclature(id),
  PRIMARY KEY (agregat_id, position), UNIQUE (agregat_id, classification_id)
);
CREATE TABLE agregat_niveau (agregat_id INTEGER REFERENCES agregat(id), niveau_id TEXT REFERENCES niveau_territorial(id),
  PRIMARY KEY (agregat_id, niveau_id));

-- Référentiel territorial daté
CREATE TABLE niveau_territorial (
  id TEXT PRIMARY KEY,                -- 'ADM0','ADM1','ADM2','ZS','AS','PROV_1966','DISTRICT_COLONIAL'
  nom TEXT NOT NULL, famille TEXT NOT NULL,   -- administratif | sanitaire | statistique | historique
  rang INTEGER NOT NULL
);
CREATE TABLE decoupage (              -- version d'un découpage
  id TEXT PRIMARY KEY,                -- 'RDC-2015' (26 provinces), 'RDC-1988' (11)
  libelle TEXT NOT NULL, date_debut TEXT, date_fin TEXT, source_id TEXT REFERENCES source(id)
);
CREATE TABLE unite_territoriale (
  id TEXT PRIMARY KEY,                -- identifiant interne stable, indépendant des P-codes
  niveau_id TEXT NOT NULL REFERENCES niveau_territorial(id),
  decoupage_id TEXT REFERENCES decoupage(id),
  nom TEXT NOT NULL, parent_id TEXT REFERENCES unite_territoriale(id),
  valide_du TEXT, valide_au TEXT,     -- NULL = toujours en vigueur
  superficie_km2 REAL, cle_r2_geometrie TEXT
);
CREATE TABLE identifiant_territorial (
  schema TEXT NOT NULL,               -- 'pcode_codab_2019','pcode_codab_2026','iso3166_2','ins','hasc','who'
  code TEXT NOT NULL,
  unite_id TEXT NOT NULL REFERENCES unite_territoriale(id),
  valide_du TEXT, valide_au TEXT,
  PRIMARY KEY (schema, code)
);
CREATE TABLE evenement_territorial (
  id TEXT PRIMARY KEY, date TEXT NOT NULL,
  type TEXT NOT NULL,                 -- creation | suppression | scission | fusion | renommage | limite | code
  description TEXT, source_id TEXT REFERENCES source(id)
);
CREATE TABLE evenement_lien (
  evenement_id TEXT REFERENCES evenement_territorial(id),
  unite_avant TEXT REFERENCES unite_territoriale(id), unite_apres TEXT REFERENCES unite_territoriale(id),
  poids_population REAL, poids_superficie REAL,
  PRIMARY KEY (evenement_id, unite_avant, unite_apres)
);

-- Millésimes, calendrier, notes, statuts
CREATE TABLE diffusion (
  id TEXT PRIMARY KEY,                -- '1001@2026-12-28'
  agregat_id INTEGER NOT NULL REFERENCES agregat(id),
  version TEXT NOT NULL,              -- SemVer de la donnée publiée : 1.0.0, 1.1.0 (révision), 2.0.0 (rupture)
  date_diffusion TEXT NOT NULL,
  type TEXT NOT NULL,                 -- initiale | revision | correction | restructuration
  notes_version TEXT,                 -- ≈ adms:versionNotes
  etape_etl TEXT NOT NULL,            -- 'data://garden/hdx/2026-12-28/cod_ps'
  cle_r2_parquet TEXT NOT NULL,       -- export immuable complet de ce millésime
  est_courante INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE calendrier (             -- ≈ /api/v3/calendario IBGE
  id INTEGER PRIMARY KEY, operation_id TEXT REFERENCES operation(id), agregat_id INTEGER REFERENCES agregat(id),
  date_prevue TEXT NOT NULL, periode_reference_debut TEXT, periode_reference_fin TEXT,
  statut TEXT NOT NULL DEFAULT 'prevu'   -- prevu | publie | reporte | annule
);
CREATE TABLE statut_observation (     -- semé avec CL_OBS_STATUS + priorité SDMX
  code TEXT PRIMARY KEY, libelle TEXT NOT NULL, priorite INTEGER NOT NULL
);
CREATE TABLE note (id INTEGER PRIMARY KEY, type TEXT NOT NULL, texte TEXT NOT NULL);  -- methodologie | avertissement | rupture | definition
CREATE TABLE note_lien (              -- ≈ AttributeRelationship SDMX / annotations OWID
  note_id INTEGER REFERENCES note(id),
  cible_type TEXT NOT NULL,           -- agregat | variable | categorie | unite_territoriale | serie | diffusion
  cible_id TEXT NOT NULL,
  periode_debut TEXT, periode_fin TEXT, unite_id TEXT,   -- restriction facultative
  PRIMARY KEY (note_id, cible_type, cible_id)
);
CREATE TABLE traduction (             -- fr = colonnes canoniques ; en/ln/sw ici
  entite TEXT NOT NULL, entite_id TEXT NOT NULL, champ TEXT NOT NULL, langue TEXT NOT NULL,
  texte TEXT NOT NULL, statut TEXT NOT NULL DEFAULT 'a_relire',   -- machine | a_relire | valide
  PRIMARY KEY (entite, entite_id, champ, langue)
);

-- ================= Bases D1 thématiques (population, sante, …) =================
CREATE TABLE serie (                  -- ≈ clé de série SDMX / « resultado » SIDRA
  id INTEGER PRIMARY KEY,
  agregat_id INTEGER NOT NULL, variable_id INTEGER NOT NULL,
  cle TEXT NOT NULL,                  -- canonique, ordre = position : 'SEXE=F|AGE=Y0T4' ; '' si aucune dimension
  UNIQUE (agregat_id, variable_id, cle)
);
CREATE TABLE serie_categorie (        -- pour filtrer sans analyser la clé
  serie_id INTEGER NOT NULL REFERENCES serie(id), classification_id TEXT NOT NULL,
  categorie_code TEXT NOT NULL, PRIMARY KEY (serie_id, classification_id)
) WITHOUT ROWID;
CREATE TABLE observation (            -- valeur COURANTE uniquement
  serie_id INTEGER NOT NULL REFERENCES serie(id),
  unite_id TEXT NOT NULL,             -- unite_territoriale.id
  periode TEXT NOT NULL,              -- '2020', '2020-Q1', '2020-05', '2019/2023'
  valeur REAL,                        -- NULL si manquante
  valeur_publiee TEXT,                -- tel que dans la source ('...', 'X', '1 263 826') si différent
  statut TEXT NOT NULL DEFAULT 'A',   -- code OBS_STATUS le plus prioritaire
  drapeaux TEXT,                      -- JSON des statuts secondaires, triés (approche « duplication »)
  conf TEXT,                          -- CONF_STATUS
  borne_inf REAL, borne_sup REAL,     -- intervalle de confiance (enquêtes)
  diffusion_id TEXT NOT NULL,
  note_id INTEGER,
  PRIMARY KEY (serie_id, unite_id, periode)
) WITHOUT ROWID;
CREATE INDEX observation_unite ON observation(unite_id, periode);
CREATE TABLE observation_revision (   -- valeurs remplacées (historique des millésimes)
  serie_id INTEGER, unite_id TEXT, periode TEXT, diffusion_id TEXT,
  valeur REAL, statut TEXT, remplacee_par TEXT NOT NULL,
  PRIMARY KEY (serie_id, unite_id, periode, diffusion_id)
) WITHOUT ROWID;
```

Choix motivés :
- **`serie` + `cle`** plutôt qu'une colonne par dimension. Un nombre quelconque de classifications est ainsi possible sans migration. C'est la structure *resultados/series* de SIDRA (§2.1.2) et la notion de clé de série SDMX (§2.2.1).
- **Observation courante + table de révisions** + **Parquet immuable par millésime dans R2**. On couvre ainsi les capacités « millésimes » de SDMX (§2.2.3) sans gonfler la table chaude : approche *validFrom/validTo* hors DSD de la BCE, plus un export complet par version, à la manière des éditions et versions de l'ONS (§2.5).
- **`statut` + `drapeaux`** : un statut principal selon la hiérarchie SDMX, plus les statuts secondaires (approche « duplication » recommandée, §2.2.4).
- **`valeur_publiee`** conserve fidèlement les symboles de la source (`...`, `X`, `-`). La règle de traduction est déclarée dans le YAML (R6).
- **Identifiant territorial interne** distinct des P-codes, avec une table de codes datée. La transition `CD10` → nouveau format, constatée dans le dépôt, devient alors une simple ligne dans `identifiant_territorial` et non une migration de données.

### R4. Périodes

- Codes texte canoniques triables : `AAAA`, `AAAA-Qn`, `AAAA-MM` (ISO 8601), `AAAA-Sn`, intervalles `AAAA/AAAA` (enquêtes pluriannuelles, comme `temporalCoverage` chez Google, §2.4).
- Une colonne `type` (A/Q/M/S/I) et des dates de début et de fin sont **dérivables** dans une vue ou une table `periode`.
- Pour la partie « histoire », des dates approximatives (« vers 1500 », « XVIᵉ siècle ») sont nécessaires. Le format **EDTF** (ISO 8601-2) est à étudier. **[non vérifié ici]**
- La correspondance exacte avec les formats de période SDMX est à vérifier avant tout export SDMX-CSV.

### R5. Règles d'additivité et totaux publiés

- Les **totaux sont stockés tels que publiés** (catégorie `_T`) et **jamais recalculés silencieusement**. Les variables portent `additive_territoire` / `additive_categories`, sur le modèle de `sumarizacao` (§2.1.2).
- L'ETL produit un **rapport de cohérence** (somme des catégories comparée au total). Au-delà d'un seuil déclaré dans le YAML, une note est attachée à l'agrégat ou à la série.
- Justification : écarts mesurés dans la COD-PS 2020 (R7).

### R6. Catalogue déclaratif YAML (« métadonnées en tant que code »)

**Arborescence** proposée dans le dépôt, entièrement validée par des JSON Schema en CI **[déduit]** :

```
catalogue/
  _schemas/*.schema.json          # JSON Schema de chaque type de fichier
  licences.yml  themes.yml  unites.yml  statuts_observation.yml
  organisations/<id>.yml
  sources/<diffuseur>/<id>.yml     # ≈ origin OWID (+ instantanés générés par l'ETL)
  operations/<id>.yml
  classifications/<id>.yml         # concept + nomenclatures versionnées + catégories
  territoire/niveaux.yml  territoire/decoupages.yml  territoire/evenements.yml
                                   # (les unités elles-mêmes sont générées depuis COD-AB, pas écrites à la main)
  variables/<theme>.yml
  agregats/<theme>/<id>-<code>.yml # structure + correspondance avec la source + règles de qualité
  dag.yml                          # ≈ DAG OWID : étapes et dépendances
```

Le même YAML **génère** :
- les seeds SQL de la base `catalogue` ;
- le JSON-LD **schema.org Dataset** de chaque page d'agrégat (SEO, Google Dataset Search, §2.4) ;
- un **catalogue DCAT 3** JSON-LD (`/catalogue.jsonld`) ;
- un **`datapackage.json` Frictionless v2** pour chaque téléchargement, avec `missingValues` libellés pour `...`/`X`/`..`.

Tables de correspondance pour les exports :

| rdcdata | DCAT | schema.org |
|---|---|---|
| `agregat` | `dcat:Dataset` | `Dataset` |
| `operation` | `dcat:DatasetSeries` (+ `dcat:inSeries`) | — |
| `diffusion` | `dcat:version` + `adms:versionNotes` + `dcat:previousVersion` | — |
| `variable` | — | `variableMeasured` (`PropertyValue`) |
| `agregat_niveau` + unités couvertes | `dcterms:spatial` | `spatialCoverage` |
| périodes min–max | `dcterms:temporal` | `temporalCoverage` (`"2020"` ou `"2001/2026"`) |

### R7. Exemple complet : COD-PS 2020, population par province × sexe × tranche d'âge

**Données réelles** (fichier en cache `data/cache/data.humdata.org/…cod_admpop_adm1_2020.csv`, 26 provinces) :
- colonnes `F_00_04, M_00_04, F_05_19, M_05_19, F_adulte, M_adulte, F_agee, M_agee, T_00_04, T_05_19, T_adulte, T_agee, F_TL, M_TL, T_TL` ;
- codes `admin1Pcode` à l'ancien format (`CD10`…).

Métadonnées HDX en cache (`package_show`) : licence « CC BY-IGO ». Avertissements du producteur :
- « les ventilations par âge et par sexe reposent sur des ratios estimés au niveau 1 (province) » ;
- les totaux « peuvent différer en raison des arrondis et des erreurs de ratio… écart maximal de 0,12 % ».

**Contrôle effectué pour cette mission** (script local sur le CSV en cache) :
- `F_TL + M_TL = T_TL` et `F_x + M_x = T_x` sont exacts dans les 26 provinces ;
- **mais** la somme des 4 tranches d'âge ≠ total dans **les 26 provinces**. Écart maximal : **6,97 %** (M, Kongo-Central), **6,63 %** (F, Maï-Ndombe), **1,61 %** (T, Kongo-Central). C'est bien au-delà des 0,12 % annoncés ;
- les bornes des tranches « adulte » et « agée » **ne sont pas documentées** dans le fichier.

→ Ces deux points justifient R5 et les champs `borne_min/max` nullables.

**`catalogue/sources/hdx/cod-ps-cod-2020.yml`**

```yaml
id: hdx.cod-ps-cod.2020
producteur: drc-im-working-group        # « DRC IM Working Group » selon HDX (dataset_source)
diffuseur: ocha-hdx
titre: "Democratic Republic of the Congo - Subnational Population Statistics"
titre_extrait: "Population par province (ADM1), 2020, par sexe et grande tranche d'âge"
citation_complete: >-
  DRC IM Working Group / OCHA RDC, « Democratic Republic of the Congo - Subnational
  Population Statistics » (COD-PS), HDX, fichier cod_admpop_adm1_2020.csv.
attribution_courte: "OCHA RDC (COD-PS)"
url_principale: https://data.humdata.org/dataset/cod-ps-cod
url_telechargement: https://data.humdata.org/dataset/d1160fa9-1d58-4f96-9df5-edbff2e80895/resource/44bafdcb-e234-4fa2-9d1a-278715384408/download/cod_admpop_adm1_2020.csv
date_publication: 2022-07-28            # Last-Modified HTTP du fichier
licence: CC-BY-IGO-3.0                  # « CC BY-IGO » sur HDX — version exacte à confirmer
type_source: estimation
avertissements: |
  Ventilations par âge et sexe fondées sur des ratios estimés au niveau provincial ;
  les totaux peuvent différer (le producteur annonce ≤ 0,12 %, rdcdata mesure jusqu'à 1,61 %).
```

**`catalogue/classifications/sexe.yml`** et **`age.yml`** (extrait)

```yaml
# sexe.yml
id: SEXE
nom: Sexe
type: nominale
nomenclatures:
  - id: SEXE.STD
    version: "1.0"
    categories:
      - {code: _T, libelle: Total, est_total: true, ordre: 0}
      - {code: F,  libelle: Femmes, parent: _T, ordre: 1}
      - {code: M,  libelle: Hommes, parent: _T, ordre: 2}
---
# age.yml
id: AGE
nom: Groupe d'âge
type: intervalle
nomenclatures:
  - id: AGE.CODPS_2020
    version: "1.0"
    description: "Grandes tranches de la COD-PS 2020 (bornes « adulte »/« âgée » non documentées par la source)."
    categories:
      - {code: _T,     libelle: Tous âges,     est_total: true, ordre: 0}
      - {code: Y0T4,   libelle: 0–4 ans,   borne_min: 0, borne_max: 4,  parent: _T, ordre: 1}
      - {code: Y5T19,  libelle: 5–19 ans,  borne_min: 5, borne_max: 19, parent: _T, ordre: 2}
      - {code: ADULTE, libelle: Adultes,   borne_min: 20, borne_max: null, parent: _T, ordre: 3}
      - {code: AGEE,   libelle: Personnes âgées, borne_min: null, borne_max: null, parent: _T, ordre: 4}
  - id: AGE.QUINQ
    version: "1.0"
    categories: [ {code: _T, est_total: true}, {code: Y0T4}, {code: Y5T9}, "…", {code: Y_GE80} ]
correspondances:
  - {de: AGE.QUINQ, vers: AGE.CODPS_2020, regles: {Y0T4: Y0T4, Y5T9: Y5T19, Y10T14: Y5T19, Y15T19: Y5T19}}
```

**`catalogue/agregats/population/1001-population-province-sexe-age-codps.yml`**

```yaml
id: 1001
code: population-province-sexe-age-codps
titre: "Population estimée par province, sexe et grande tranche d'âge (COD-PS)"
operation: cod-ps
theme: population.structure
periodicite: irregulier
est_historique: false
niveau_traitement: mineur          # renommage + pivot uniquement (sens OWID)
sources: [{id: hdx.cod-ps-cod.2020, role: principale}]
variables:
  - {id: 1, code: population_estimee, unite: personnes, type_valeur: effectif,
     additive_territoire: true, additive_categories: true, decimales: 0}
dimensions:                         # ordre = position dans la clé de série
  - {position: 1, classification: SEXE, nomenclature: SEXE.STD}
  - {position: 2, classification: AGE,  nomenclature: AGE.CODPS_2020}
niveaux_territoriaux: [ADM1]        # ADM0 et ADM2 : fichiers adm0/adm2 de la même source, à ajouter
statut_par_defaut: E                # OBS_STATUS « estimated value »
notes:
  - type: avertissement
    cible: agregat
    texte: >-
      Les sommes par tranche d'âge ne correspondent pas exactement aux totaux publiés
      (écart jusqu'à 7 % par sexe). Les totaux sont repris tels que publiés par la source.
extraction:                         # transformation déclarative (étape « meadow »)
  instantane: snapshot://hdx/2026-12-28/cod_admpop_adm1_2020.csv
  format: csv
  encodage: utf-8-sig
  territoire: {colonne: admin1Pcode, schema: pcode_codab_2019}
  periode: {constante: "2020"}
  valeurs_manquantes: {"<Null>": null}
  pivot:
    motif: '^(?P<SEXE>F|M|T)_(?P<AGE>00_04|05_19|adulte|agee|TL)$'
    variable: population_estimee
    recodage:
      SEXE: {F: F, M: M, T: _T}
      AGE:  {"00_04": Y0T4, "05_19": Y5T19, adulte: ADULTE, agee: AGEE, TL: _T}
qualite:
  controles:
    - {type: somme_categories, dimension: AGE, tolerance_relative: 0.0012, action: note}
    - {type: somme_categories, dimension: SEXE, tolerance_relative: 0.0, action: erreur}
    - {type: couverture, niveau: ADM1, attendu: 26}
```

**Lignes produites** (base D1 `population`, province de Kinshasa, ancien P-code `CD10` → identifiant interne via `identifiant_territorial`) :

| serie.cle | unite_id | periode | valeur | statut | diffusion_id |
|---|---|---|---|---|---|
| `SEXE=_T\|AGE=_T` | `cd-kinshasa` | 2020 | 9 924 784 | E | `1001@2026-12-28` |
| `SEXE=F\|AGE=_T` | `cd-kinshasa` | 2020 | 5 220 436 | E | `1001@2026-12-28` |
| `SEXE=M\|AGE=_T` | `cd-kinshasa` | 2020 | 4 704 348 | E | `1001@2026-12-28` |
| `SEXE=F\|AGE=Y0T4` | `cd-kinshasa` | 2020 | 1 035 155 | E | `1001@2026-12-28` |
| `SEXE=_T\|AGE=Y0T4` | `cd-kinshasa` | 2020 | 2 076 265 | E | `1001@2026-12-28` |
| `SEXE=_T\|AGE=AGEE` | `cd-kinshasa` | 2020 | 123 067 | E | `1001@2026-12-28` |

Volumétrie : 15 séries (3 sexes × 5 âges) × 26 provinces × 1 période = **390 observations**. La somme nationale de `T_TL` vaut 103 199 358, ce qui sert de contrôle.

Requête API équivalente, en reprenant la syntaxe SIDRA **[proposition]** :
`GET /v1/agregats/1001/donnees?variables=1&periodes=2020&territoires=ADM1[all]&classifications=SEXE[F,M];AGE[all]&vue=plate`

### R8. API publique : calquer SIDRA, exporter vers les standards

Points d'accès à prévoir **[proposition]** :
- `/v1/agregats` (filtres `theme`, `operation`, `niveau`, `periodicite`) ;
- `/v1/agregats/{id}/metadonnees` (même forme que `metadados` IBGE) ;
- `/periodes`, `/territoires/{niveau}`, `/donnees` (vues `plate` | `cube`) ;
- `/v1/territoires/{niveau}[/{id}]` (hiérarchie des parents, comme localidades) ;
- `/v1/calendrier` ;
- `/v1/diffusions/{id}`.

Exports : CSV + `datapackage.json`, Parquet, JSON-LD DCAT, puis SDMX-CSV en phase 2.

### R9. ETL en étapes versionnées à la OWID

- `snapshot://<diffuseur>/<AAAA-MM-JJ>/<fichier>` : fichier brut dans R2 + sha256, rôle tenu par l'actuel `cache.py` ;
- `data://meadow/…` : Parquet tabulaire brut, produit à partir du bloc `extraction` ;
- `data://garden/…` : harmonisation des P-codes et des catégories, contrôles `qualite` ;
- `data://publication/…` : chargement D1 + exports R2 + création d'une `diffusion`.

Le DAG est déclaré dans `catalogue/dag.yml`. Les sommes de contrôle évitent de republier les séries qui n'ont pas changé, comme `dataChecksum` chez OWID.

### R10. Gouvernance du catalogue

- Chaque modification de YAML passe par une PR, la validation JSON Schema et des tests de cohérence (clés étrangères, catégories utilisées, licences).
- `agregat.id`, `variable.id` et les codes de catégories ne sont **jamais réutilisés** ; un agrégat abandonné passe en statut `obsolete` + `remplace_par`. C'est la stabilité des identifiants SIDRA (§2.1.2) et des artefacts maintenables SDMX (§2.2.3).

---

## 4. Risques et points d'attention

1. **Documentation IBGE inaccessible** (défi anti-robot). Une partie de la section 2.1 repose sur des sources secondaires. Avant de figer la syntaxe de l'API rdcdata « à la SIDRA », un humain devrait relire https://servicodados.ibge.gov.br/api/docs/agregados?versao=3 dans un navigateur.
2. **Sur-ingénierie** : le modèle couvre beaucoup de cas (millésimes, événements territoriaux, correspondances). Pour le MVP, on peut **créer toutes les tables tout de suite**, mais ne remplir que `agregat`, `variable`, `classification/nomenclature/categorie`, `unite_territoriale/identifiant_territorial`, `serie`, `observation` et `diffusion`, avec une seule diffusion par agrégat.
3. **D1 sans jointure entre bases** : les filtres par catégorie et par territoire doivent pouvoir s'exécuter dans la base thématique. D'où la duplication des référentiels, qui crée un risque de désynchronisation. À trancher avec la mission Cloudflare.
4. **Taille de `serie.cle`** : la clé texte doit être canonique (ordre = `position`, séparateurs fixes). Sinon des doublons de séries apparaîtront. Un test unitaire est indispensable.
5. **Qualité des sources** : la COD-PS 2020 n'est pas cohérente en interne (R7) et les bornes d'âge ne sont pas définies. Afficher ces données sans avertissement **mettrait en jeu la crédibilité du portail**. Les notes doivent être visibles dans l'interface.
6. **Licences hétérogènes** (CC BY-IGO, CC BY 4.0, Banque mondiale…) : un agrégat qui combine des sources hérite de la **licence la plus stricte**, comme chez OWID pour `minor`. Ce n'est pas automatique pour `major` : arbitrage juridique nécessaire.
7. **Identifiants territoriaux mouvants** : constat dans le dépôt (CD10 → nouveau format). Les métadonnées COD-AB en cache mentionnent aussi que **six P-codes de zones de santé désignent désormais une autre zone**. Ne **jamais** utiliser un P-code comme clé primaire.
8. **Sensibilité des données ethniques et historiques** : l'option `est_historique` et la famille de niveaux « historique » doivent garantir une **séparation stricte** dans l'API et l'interface. Le modèle le permet ; la règle éditoriale reste à écrire.

## 5. Questions ouvertes

1. Conventions de codes : adopter les codes SDMX transversaux (`_T`, `_Z`, `F`/`M`, `Y0T4`, `Y_GE65`) tels quels ? À vérifier dans `SDMx_Guidelines_for_CDCL-1.docx` et dans les codelists du registre SDMX.
2. Format des identifiants internes de territoire : slug lisible (`cd-kinshasa`) ou code opaque (ULID) ? Un slug peut changer avec un renommage ; un code opaque est stable mais illisible.
3. Faut-il un niveau « dimension temporelle » non annuelle dès le MVP (données mensuelles DHIS2 / SNIS) ? Le modèle le permet ; la question est celle de la volumétrie dans D1.
4. Où stocker les intervalles de confiance des enquêtes (EDS, MICS) : colonnes `borne_inf/sup` (proposé) ou mesures multiples à la SDMX 3.0 ?
5. Correspondance 11 → 26 provinces (2015) : quelles pondérations (population, superficie) et quelle source officielle ? À confier à la mission territoire/histoire.
6. Bornes réelles des tranches « adulte » / « agée » de la COD-PS : demander à OCHA RDC ou chercher la méthodologie du fichier `drc_zs_population_2019_2020`.
7. Version exacte de la licence CC BY-IGO (3.0 ?) indiquée par HDX pour COD-PS et COD-AB. Les avertissements COD-AB parlent aussi de « Licence CC BY 4.0 » pour la couche GRID3 : à clarifier.
8. Faut-il publier un export SDMX (SDMX-CSV 2.0) dès la phase 2 pour être moissonné par des agrégateurs (ONU, BAD) ? Le modèle le rend possible ; l'effort est à estimer.
9. Gabarits textuels multilingues (Jinja par dimension, comme OWID) pour générer les titres de séries en fr/en/ln/sw : à valider avec la mission i18n.

## 6. Sources

| URL | Statut |
|---|---|
| https://servicodados.ibge.gov.br/api/docs/agregados?versao=3 | **inaccessible** (403, défi Cloudflare) |
| https://servicodados.ibge.gov.br/api/docs/localidades | **inaccessible** (403) |
| https://servicodados.ibge.gov.br/api/docs/malhas?versao=3 | **inaccessible** (403) |
| https://sidra.ibge.gov.br/ ; https://apisidra.ibge.gov.br/home/ajuda | **inaccessibles** (403) |
| https://www.ibge.gov.br/geociencias/organizacao-do-territorio/estrutura-territorial/23701-divisao-territorial-brasileira.html | **inaccessible** (403) ; contenu vu par extrait de recherche |
| https://www.ibge.gov.br/calendario-de-divulgacao.html ; https://metadados.ibge.gov.br/ ; https://www.ibge.gov.br/explica/codigos-dos-municipios.php | **inaccessibles** (403) |
| https://servicodados.ibge.gov.br/api/v3/agregados/6579/metadados | lue (réponse API, 1 requête) |
| https://servicodados.ibge.gov.br/api/v3/calendario/ | lue (réponse API, 1 requête) |
| https://agenciadenoticias.ibge.gov.br/pt/agencia-noticias/46255-… | **inaccessible** (403) ; extrait de recherche |
| https://biblioteca.ibge.gov.br/visualizacao/periodicos/20/aeb_2020.pdf ; aeb_2018.pdf | non lus ; extraits de recherche |
| https://ex-ibge.hexdocs.pm/ExIbge.Aggregate.html | lue (secondaire) |
| https://www.firecrawl.dev/alexandria/agents/providers/servicodados-ibge-gov-br | lue (secondaire) |
| https://sdmx.org/standards-2/ | lue |
| https://sdmx.org/about-sdmx/sdmx-glossary/ | lue |
| https://sdmx.org/guidelines/ | lue |
| https://sdmx.org/wp-content/uploads/SDMx_3-0-0_SECTION_2_FINAL-1_0.pdf | lue (extraction texte, §0, 1.3, 3.2, 4.3–4.4, 5.3) |
| https://sdmx.org/wp-content/uploads/OBS_STATUS_Implementation_2_0.docx | lue |
| https://sdmx.org/wp-content/uploads/GUIDELINES_FOR_WORKING_WITH_VINTAGES_IN_SDMx_version_1_0.docx | lue (début) |
| https://sdmx.org/wp-content/uploads/SDMx_Guidelines_for_CDCL-1.docx | téléchargée, non exploitée en détail |
| https://github.com/owid/etl | lue |
| https://docs.owid.io/projects/etl/architecture/ | lue |
| https://docs.owid.io/projects/etl/architecture/workflow/ | lue |
| https://docs.owid.io/projects/etl/architecture/design/uri/ | lue |
| https://docs.owid.io/projects/etl/architecture/design/dag/ | lue |
| https://docs.owid.io/projects/etl/architecture/design/common-format/ | lue |
| https://docs.owid.io/projects/etl/architecture/metadata/reference/ | lue |
| https://docs.owid.io/projects/etl/architecture/metadata/structuring-yaml/ | lue |
| https://github.com/owid/owid-grapher/tree/master/db/docs | lue |
| https://github.com/owid/owid-grapher/blob/master/db/docs/README.md | lue |
| https://github.com/owid/owid-grapher/blob/master/db/docs/variables.yml | lue |
| https://github.com/owid/owid-grapher/blob/master/db/docs/entities.yml | lue |
| https://www.w3.org/TR/vocab-dcat-3/ | lue (0–200 000 caractères sur 356 000) |
| https://semiceu.github.io/DCAT-AP/releases/3.0.0/ | lue (partiellement) |
| https://developers.google.com/search/docs/appearance/structured-data/dataset | lue |
| https://schema.org/Dataset | lue |
| https://datapackage.org/standard/data-package/ | lue |
| https://datapackage.org/standard/table-schema/ | lue |
| https://www.w3.org/TR/tabular-metadata/ | lue (0–100 000 caractères) |
| https://ddialliance.org/ | lue |
| https://ddialliance.org/learn/what-is-ddi | **inaccessible** (404) |
| https://ddialliance.org/ddi-codebook | lue |
| https://ddialliance.org/ddi-lifecycle | lue |
| https://developer.ons.gov.uk/ | lue |
| https://developer.ons.gov.uk/dataset/ | lue |
| https://developer.ons.gov.uk/observations/ | lue |
| https://www.insee.fr/fr/information/8184146 | lue |
| https://www.insee.fr/fr/information/8184173 | lue |
| https://insee.fr/fr/information/8203036 | lue |
| https://portail-api.insee.fr/catalog/all | **inaccessible** (page vide / erreur) |
| https://www.statssa.gov.za/?page_id=1417 ; https://isibaloweb.statssa.gov.za/pages/dataapps.php | **contenu vide** |
| Fichiers locaux : `data/cache/data.humdata.org/*package_show.json`, `…cod_admpop_adm1_2020.csv`, `migrations/0001_init.sql` | lus |
