-- Base D1 « catalogue » : référentiel partagé par toutes les couches.
-- Métadonnées, vocabulaires, taxonomie, codelists, territoire versionné, périodes historiques, sources,
-- licences, méthodes, provenance, millésimes, calendrier, notes et traductions.
-- Conventions : identifiants SQL en anglais ; textes canoniques en français ; autres langues dans
-- `translation`. Les tables sont dans l'ordre des dépendances (clés étrangères toujours actives sous D1).
-- Voir docs/02-architecture/modele-de-donnees.md et les ADR 0002, 0004, 0005, 0022.

-- ───────────────────────────── Vocabulaires ouverts (revue du plan, B2) ─────────────────────────────
-- Toute liste susceptible de s'allonger est une table semée depuis catalog/vocabulaires.yml.
-- Ajouter une valeur = une ligne de YAML, jamais une migration. Les CHECK ne servent qu'aux ensembles fermés.

CREATE TABLE ref_organisation_kind     (code TEXT PRIMARY KEY, label TEXT NOT NULL, description TEXT, position INTEGER);
CREATE TABLE ref_source_type           (code TEXT PRIMARY KEY, label TEXT NOT NULL, description TEXT, position INTEGER);
CREATE TABLE ref_data_nature           (code TEXT PRIMARY KEY, label TEXT NOT NULL, description TEXT, position INTEGER,
                                        requires_uncertainty INTEGER NOT NULL DEFAULT 0 CHECK (requires_uncertainty IN (0,1)));
CREATE TABLE ref_operation_kind        (code TEXT PRIMARY KEY, label TEXT NOT NULL, description TEXT, position INTEGER);
CREATE TABLE ref_value_type            (code TEXT PRIMARY KEY, label TEXT NOT NULL, description TEXT, position INTEGER);
CREATE TABLE ref_periodicity           (code TEXT PRIMARY KEY, label TEXT NOT NULL, description TEXT, position INTEGER);
CREATE TABLE ref_uncertainty_type      (code TEXT PRIMARY KEY, label TEXT NOT NULL, description TEXT, position INTEGER);
CREATE TABLE ref_note_kind             (code TEXT PRIMARY KEY, label TEXT NOT NULL, description TEXT, position INTEGER);
CREATE TABLE ref_target_type           (code TEXT PRIMARY KEY, label TEXT NOT NULL, description TEXT, position INTEGER);
CREATE TABLE ref_territorial_family    (code TEXT PRIMARY KEY, label TEXT NOT NULL, description TEXT, position INTEGER);
CREATE TABLE ref_hierarchy             (code TEXT PRIMARY KEY, label TEXT NOT NULL, description TEXT, position INTEGER);
CREATE TABLE ref_unit_kind             (code TEXT PRIMARY KEY, label TEXT NOT NULL, description TEXT, position INTEGER,
                                        id_prefix TEXT);   -- segment d'identifiant : 'prov', 'zs', 'marche'… (ADR 0005)
CREATE TABLE ref_territorial_event_kind(code TEXT PRIMARY KEY, label TEXT NOT NULL, description TEXT, position INTEGER);

-- ───────────────────────────── Licences et organisations ─────────────────────────────

CREATE TABLE licence (
  id               TEXT PRIMARY KEY,          -- SPDX ('CC-BY-4.0') ou 'LicenseRef-…'
  name             TEXT NOT NULL,
  url              TEXT,                      -- URL versionnée (exigée par schema.org)
  licence_class    TEXT NOT NULL CHECK (licence_class IN
                     ('open','share_alike','non_commercial','contractual','unknown')),   -- ensemble fermé (ADR 0010)
  redistribution   TEXT NOT NULL CHECK (redistribution IN ('full','aggregate_only','link_only','none')),
  commercial_use   INTEGER NOT NULL CHECK (commercial_use IN (0,1)),
  attribution_template TEXT,                  -- gabarit TASL (ADR 0010)
  note             TEXT
);

CREATE TABLE organisation (
  id           TEXT PRIMARY KEY,              -- 'ins-rdc', 'ocha', 'banque-mondiale'
  name         TEXT NOT NULL,
  acronym      TEXT,
  kind         TEXT NOT NULL REFERENCES ref_organisation_kind(code),
  url          TEXT,
  wikidata_qid TEXT
);

-- ───────────────────────────── Taxonomie (rapport 07, catalog/themes.yml) ─────────────────────────────

CREATE TABLE theme (
  id             TEXT PRIMARY KEY,            -- 'sante.maladies-transmissibles.paludisme'
  parent_id      TEXT REFERENCES theme(id),   -- chargé parents d'abord (ordre topologique, ADR 0022)
  level          INTEGER NOT NULL CHECK (level IN (1,2,3)),  -- domaine, thème, sous-thème : profondeur maximale décidée (ADR 0004)
  slug           TEXT NOT NULL,
  position       INTEGER NOT NULL,
  label          TEXT NOT NULL,               -- libellé français canonique
  db_name        TEXT,                        -- base LOGIQUE par défaut des agrégats du thème (db/databases.json) ; NULL = graphe seul
  status         TEXT NOT NULL DEFAULT 'prevu' CHECK (status IN ('prevu','actif','obsolete')),
  sensitive      INTEGER NOT NULL DEFAULT 0 CHECK (sensitive IN (0,1)),
  is_historical  INTEGER NOT NULL DEFAULT 0 CHECK (is_historical IN (0,1)),
  replaced_by    TEXT REFERENCES theme(id),
  since_version  TEXT NOT NULL                -- version de themes.yml
);
CREATE INDEX theme_parent ON theme(parent_id, position);
CREATE TABLE theme_layer (                    -- un thème peut relever de plusieurs couches (revue B3, ADR 0003)
  theme_id TEXT NOT NULL REFERENCES theme(id),
  layer    TEXT NOT NULL CHECK (layer IN ('statistique','histoire','connaissance')),   -- ensemble fermé
  PRIMARY KEY (theme_id, layer)
) WITHOUT ROWID;
CREATE TABLE theme_sdg (theme_id TEXT NOT NULL REFERENCES theme(id), target TEXT NOT NULL,   -- cible ODD : '3.3'
  PRIMARY KEY (theme_id, target)) WITHOUT ROWID;
CREATE TABLE theme_csa (theme_id TEXT NOT NULL REFERENCES theme(id), code TEXT NOT NULL,     -- CSA 2.0 (ONU)
  PRIMARY KEY (theme_id, code)) WITHOUT ROWID;

CREATE TABLE collection (                     -- regroupements transversaux : ODD, genre, profils provinciaux (rapport 07 §R3)
  id          TEXT PRIMARY KEY,
  label       TEXT NOT NULL,
  description TEXT
);

-- ───────────────────────────── Sources, méthodes et provenance (rapports 01, 06, 09) ─────────────────────────────

CREATE TABLE source (                         -- une publication d'un producteur (≈ origin OWID)
  id              TEXT PRIMARY KEY,           -- 'hdx.cod-ps-cod', 'banque-mondiale.wdi'
  producer_id     TEXT NOT NULL REFERENCES organisation(id),
  distributor_id  TEXT REFERENCES organisation(id),   -- ex. HDX diffuse une donnée OCHA
  title           TEXT NOT NULL,
  citation        TEXT NOT NULL,
  attribution     TEXT NOT NULL,              -- mention courte affichée sous les graphiques
  landing_url     TEXT NOT NULL,
  licence_id      TEXT NOT NULL REFERENCES licence(id),
  source_type     TEXT NOT NULL REFERENCES ref_source_type(code),
  nature          TEXT NOT NULL REFERENCES ref_data_nature(code),
  published_at    TEXT,
  producer_version TEXT,
  next_release_expected TEXT,
  caveats         TEXT,                       -- avertissements du producteur, recopiés
  status          TEXT NOT NULL DEFAULT 'actif' CHECK (status IN ('prevu','actif','suspendu','obsolete'))
);

CREATE TABLE method (                         -- méthode de calcul ou de modélisation, versionnée (rapport 09 rec. 4)
  id          TEXT PRIMARY KEY,               -- 'zonal-hansen@1'
  label       TEXT NOT NULL,
  description TEXT NOT NULL,
  reference_url TEXT,
  citation    TEXT,
  model_reference_year INTEGER                -- année de référence d'un modèle (ex. WorldPop)
);

CREATE TABLE source_file (                    -- fichier brut immuable (prov:Entity)
  sha256          TEXT PRIMARY KEY,
  source_id       TEXT NOT NULL REFERENCES source(id),
  url             TEXT NOT NULL,
  r2_key          TEXT NOT NULL,
  bytes           INTEGER,
  media_type      TEXT,
  retrieved_at    TEXT NOT NULL,              -- UTC ISO 8601
  http_last_modified TEXT,
  http_etag       TEXT
);

CREATE TABLE etl_run (                        -- exécution du pipeline (prov:Activity)
  id              TEXT PRIMARY KEY,           -- horodatage UTC + suffixe
  pipeline        TEXT NOT NULL,
  started_at      TEXT NOT NULL,
  ended_at        TEXT,
  status          TEXT NOT NULL CHECK (status IN ('en_cours','succes','echec')),
  git_commit      TEXT,
  lockfile_sha256 TEXT,                       -- empreinte de etl/uv.lock
  container_image TEXT,                       -- digest de l'image (phase Containers)
  params_json     TEXT,
  triggered_by    TEXT NOT NULL               -- 'cron' | 'manuel' | 'agent'
);
CREATE TABLE etl_run_input (
  run_id             TEXT NOT NULL REFERENCES etl_run(id),
  source_file_sha256 TEXT NOT NULL REFERENCES source_file(sha256),
  PRIMARY KEY (run_id, source_file_sha256)
) WITHOUT ROWID;

CREATE TABLE operation (                      -- opération statistique (enquête, recensement…) ≈ dcat:DatasetSeries
  id              TEXT PRIMARY KEY,           -- 'cod-ps', 'eds-rdc', 'wdi', 'rgph'
  title           TEXT NOT NULL,
  kind            TEXT NOT NULL REFERENCES ref_operation_kind(code),
  producer_id     TEXT REFERENCES organisation(id),
  periodicity     TEXT REFERENCES ref_periodicity(code),
  methodology_url TEXT,
  description     TEXT
);

-- ───────────────────────────── Concepts statistiques (SDMX, rapport 01, ADR 0004) ─────────────────────────────

CREATE TABLE unit_of_measure (id TEXT PRIMARY KEY, label TEXT NOT NULL, symbol TEXT);

CREATE TABLE classification (                 -- concept de nomenclature : SEXE, AGE, PAYS, CIM-11…
  id          TEXT PRIMARY KEY,
  name        TEXT NOT NULL,
  description TEXT,
  kind        TEXT NOT NULL CHECK (kind IN ('nominale','ordinale','intervalle'))   -- ensemble fermé
);
CREATE TABLE codelist (                       -- nomenclature versionnée
  id                TEXT PRIMARY KEY,         -- 'SEXE.STD', 'AGE.CODPS_2020', 'PAYS.M49'
  classification_id TEXT NOT NULL REFERENCES classification(id),
  version           TEXT NOT NULL,
  valid_from        TEXT,
  description       TEXT,
  source_url        TEXT,
  licence_id        TEXT REFERENCES licence(id),
  is_territorial    INTEGER NOT NULL DEFAULT 0 CHECK (is_territorial IN (0,1))  -- codes = unit.id (2ᵉ dimension territoriale)
);
CREATE TABLE category (
  codelist_id  TEXT NOT NULL REFERENCES codelist(id),
  code         TEXT NOT NULL,                 -- conventions SDMX : '_T', '_Z', '_U', 'F', 'Y0T4'
  label        TEXT NOT NULL,
  parent_code  TEXT,
  position     INTEGER,
  is_total     INTEGER NOT NULL DEFAULT 0 CHECK (is_total IN (0,1)),
  lower_bound  REAL,                          -- intervalles ; NULL si non documenté
  upper_bound  REAL,
  entity_id    TEXT,                          -- connaissance.entity.id (ex. candidat → personne), sans FK inter-bases
  PRIMARY KEY (codelist_id, code)
) WITHOUT ROWID;
CREATE TABLE category_map (                   -- correspondances entre nomenclatures
  from_codelist TEXT NOT NULL REFERENCES codelist(id), from_code TEXT NOT NULL,
  to_codelist   TEXT NOT NULL REFERENCES codelist(id), to_code   TEXT NOT NULL,
  weight        REAL NOT NULL DEFAULT 1.0,
  PRIMARY KEY (from_codelist, from_code, to_codelist, to_code)
) WITHOUT ROWID;

CREATE TABLE dimension (                      -- rôle d'une nomenclature dans un tableau (SDMX : concept de dimension)
  id                TEXT PRIMARY KEY,         -- 'SEXE', 'AGE', 'PAYS_ORIGINE', 'PAYS_DESTINATION', 'MARCHE'
  label             TEXT NOT NULL,
  classification_id TEXT NOT NULL REFERENCES classification(id),
  description       TEXT
);

CREATE TABLE variable (                       -- globale, réutilisable entre agrégats
  id              INTEGER PRIMARY KEY,        -- stable, jamais réutilisé
  code            TEXT NOT NULL UNIQUE,       -- 'population_estimee'
  name            TEXT NOT NULL,
  definition      TEXT,
  unit_id         TEXT NOT NULL REFERENCES unit_of_measure(id),
  unit_mult       INTEGER NOT NULL DEFAULT 0, -- puissance de 10 (SDMX UNIT_MULT)
  decimals        INTEGER,
  value_type      TEXT NOT NULL REFERENCES ref_value_type(code),
  value_codelist_id TEXT REFERENCES codelist(id),   -- variables codées (phase IPC, régime…) → observation.value_code
  additive_territory  INTEGER NOT NULL CHECK (additive_territory IN (0,1)),
  additive_categories INTEGER NOT NULL CHECK (additive_categories IN (0,1)),
  weight_variable_id  INTEGER REFERENCES variable(id)
);

-- ───────────────────────────── Référentiel territorial versionné (rapport 04, ADR 0005) ─────────────────────────────

CREATE TABLE territorial_level (
  id     TEXT PRIMARY KEY,                    -- 'ADM0','ADM1','ADM2','ZS','AS','PAYS','POINT',…
  name   TEXT NOT NULL,
  family TEXT NOT NULL REFERENCES ref_territorial_family(code),
  rank   INTEGER NOT NULL
);
CREATE TABLE division_version (               -- un état cohérent d'une hiérarchie
  id            TEXT PRIMARY KEY,             -- 'adm-2015', 'adm-1988', 'sante-codab-2026', 'monde-m49'
  hierarchy     TEXT NOT NULL REFERENCES ref_hierarchy(code),
  label         TEXT NOT NULL,
  valid_from    TEXT NOT NULL,
  valid_to      TEXT,
  legal_text    TEXT,
  source_url    TEXT,
  reliability   TEXT NOT NULL CHECK (reliability IN ('officiel','operationnel','secondaire','reconstruit'))
);
CREATE TABLE unit (                           -- identifiant interne stable, NON hiérarchique (revue I15)
  id            TEXT PRIMARY KEY,             -- 'cd', 'cd.prov.kinshasa', 'cd.zs.barumbu', 'ao.hist.cabinda', 'cd.marche.gambela'
  kind          TEXT NOT NULL REFERENCES ref_unit_kind(code),
  name          TEXT NOT NULL,                -- nom officiel courant (français)
  valid_from    TEXT,                         -- intervalles semi-ouverts [valid_from, valid_to)
  valid_to      TEXT,
  date_precision TEXT CHECK (date_precision IN ('jour','mois','annee','approximative')),
  status        TEXT NOT NULL DEFAULT 'officiel' CHECK (status IN ('officiel','operationnel','de_facto','reconstruit')),
  seat_unit_id  TEXT REFERENCES unit(id),     -- chef-lieu : posé en seconde passe (ADR 0022)
  geometry_type TEXT NOT NULL DEFAULT 'polygone' CHECK (geometry_type IN ('polygone','point','ligne','aucune')),
  area_km2      REAL,
  area_source   TEXT,
  geom_r2_key   TEXT,
  geom_quality  TEXT CHECK (geom_quality IN
                  ('legale_numerisee','derivee_sante','reconstruite_agregation','approximative')),
  note          TEXT
);
CREATE TABLE unit_membership (                -- hiérarchies multiples et versionnées
  unit_id     TEXT NOT NULL REFERENCES unit(id),
  division_id TEXT NOT NULL REFERENCES division_version(id),
  level_id    TEXT NOT NULL REFERENCES territorial_level(id),
  parent_id   TEXT REFERENCES unit(id),
  PRIMARY KEY (unit_id, division_id)
) WITHOUT ROWID;
CREATE INDEX unit_membership_parent ON unit_membership(division_id, parent_id);
CREATE TABLE unit_code (                      -- codes externes multiples et datés
  unit_id     TEXT NOT NULL REFERENCES unit(id),
  system      TEXT NOT NULL,                  -- 'pcode_codab_2026','pcode_grid3','pcode_v01','iso3166_1','iso3166_2','hasc','m49',
                                              -- 'igc','ins','dhis2_uid','wikidata','osm_relation','grid3'
  code        TEXT NOT NULL,
  valid_from  TEXT NOT NULL DEFAULT '',       -- '' = inconnu (clé primaire non nulle)
  valid_to    TEXT,
  source_id   TEXT REFERENCES source(id),
  source_version TEXT,                        -- version / date « updated » de la source (rapport 04 rec. 1)
  PRIMARY KEY (system, code, unit_id, valid_from)
) WITHOUT ROWID;
CREATE INDEX unit_code_unit ON unit_code(unit_id);
CREATE TABLE unit_name (                      -- noms multilingues et historiques
  unit_id     TEXT NOT NULL REFERENCES unit(id),
  lang        TEXT NOT NULL,                  -- BCP 47 : fr, en, ln, sw-CD, ktu, lua
  name        TEXT NOT NULL,
  name_type   TEXT NOT NULL CHECK (name_type IN ('officiel','ancien','variante','exonyme','graphie_source')),
  pejorative  INTEGER NOT NULL DEFAULT 0 CHECK (pejorative IN (0,1)),
  valid_from  TEXT, valid_to TEXT,
  source      TEXT,
  PRIMARY KEY (unit_id, lang, name, name_type)
) WITHOUT ROWID;
CREATE TABLE territorial_event (               -- généalogie des unités (cf. NUTS)
  id            TEXT PRIMARY KEY,
  event_date    TEXT NOT NULL,
  date_precision TEXT,
  kind          TEXT NOT NULL REFERENCES ref_territorial_event_kind(code),
  legal_text    TEXT,
  source_url    TEXT,
  reliability   TEXT
);
CREATE TABLE territorial_event_unit (
  event_id    TEXT NOT NULL REFERENCES territorial_event(id),
  unit_id     TEXT NOT NULL REFERENCES unit(id),
  role        TEXT NOT NULL CHECK (role IN ('avant','apres')),
  PRIMARY KEY (event_id, unit_id, role)
) WITHOUT ROWID;
CREATE TABLE correspondence (                 -- passages pondérés entre versions
  from_unit     TEXT NOT NULL REFERENCES unit(id),
  to_unit       TEXT NOT NULL REFERENCES unit(id),
  method        TEXT NOT NULL CHECK (method IN ('identite','inclusion','surface','population','expert')),
  weight        REAL NOT NULL CHECK (weight >= 0 AND weight <= 1),   -- part de from_unit affectée à to_unit
  weight_year   INTEGER NOT NULL DEFAULT 0,
  weight_source TEXT,
  PRIMARY KEY (from_unit, to_unit, method, weight_year)
) WITHOUT ROWID;

-- ───────────────────────────── Agrégats ─────────────────────────────

CREATE TABLE aggregate (                      -- tableau publié ≈ dataflow SDMX / dcat:Dataset
  id              INTEGER PRIMARY KEY,        -- stable : /fr/agregats/1001 ; jamais réutilisé ; plages par domaine
  code            TEXT NOT NULL UNIQUE,       -- slug français
  operation_id    TEXT REFERENCES operation(id),
  db_name         TEXT NOT NULL,              -- base LOGIQUE des observations : seule source de vérité (revue I2)
  title           TEXT NOT NULL,
  description     TEXT,
  periodicity     TEXT NOT NULL REFERENCES ref_periodicity(code),
  nature          TEXT NOT NULL REFERENCES ref_data_nature(code),
  method_id       TEXT REFERENCES method(id),
  uncertainty_type TEXT REFERENCES ref_uncertainty_type(code),   -- obligatoire si la nature l'exige (contrôle CI)
  confidence_level REAL,                      -- 0.95 pour un IC à 95 %
  is_historical   INTEGER NOT NULL DEFAULT 0 CHECK (is_historical IN (0,1)),
  status          TEXT NOT NULL DEFAULT 'brouillon' CHECK (status IN ('brouillon','publie','obsolete')),
  replaced_by     INTEGER REFERENCES aggregate(id),
  processing_level TEXT NOT NULL CHECK (processing_level IN ('mineur','majeur')),
  processing_description TEXT,
  default_obs_status TEXT NOT NULL DEFAULT 'A',
  structure_version INTEGER NOT NULL DEFAULT 1,
  CHECK (is_historical = (db_name = 'histoire'))   -- « référence historique » ⇔ base histoire (revue M1)
);
CREATE TABLE aggregate_theme (
  aggregate_id INTEGER NOT NULL REFERENCES aggregate(id),
  theme_id     TEXT NOT NULL REFERENCES theme(id),
  role         TEXT NOT NULL CHECK (role IN ('principal','secondaire')),
  PRIMARY KEY (aggregate_id, theme_id)
) WITHOUT ROWID;
CREATE UNIQUE INDEX aggregate_theme_principal ON aggregate_theme(aggregate_id) WHERE role = 'principal';
CREATE TABLE aggregate_source (
  aggregate_id INTEGER NOT NULL REFERENCES aggregate(id),
  source_id    TEXT NOT NULL REFERENCES source(id),
  role         TEXT NOT NULL DEFAULT 'principale' CHECK (role IN ('principale','complementaire','ponderation')),
  PRIMARY KEY (aggregate_id, source_id)
) WITHOUT ROWID;
CREATE TABLE aggregate_variable (
  aggregate_id INTEGER NOT NULL REFERENCES aggregate(id),
  variable_id  INTEGER NOT NULL REFERENCES variable(id),
  position     INTEGER NOT NULL,
  decimals     INTEGER,
  PRIMARY KEY (aggregate_id, variable_id)
) WITHOUT ROWID;
CREATE TABLE aggregate_dimension (            -- la « DSD » ; position = ordre dans la clé de série
  aggregate_id INTEGER NOT NULL REFERENCES aggregate(id),
  position     INTEGER NOT NULL,
  dimension_id TEXT NOT NULL REFERENCES dimension(id),
  codelist_id  TEXT NOT NULL REFERENCES codelist(id),   -- de la classification de la dimension (contrôle CI)
  PRIMARY KEY (aggregate_id, position),
  UNIQUE (aggregate_id, dimension_id)          -- une même classification peut servir deux fois (origine × destination)
);
CREATE TABLE aggregate_level (                -- niveaux territoriaux publiés et version de découpage
  aggregate_id INTEGER NOT NULL REFERENCES aggregate(id),
  level_id     TEXT NOT NULL REFERENCES territorial_level(id),
  division_id  TEXT NOT NULL REFERENCES division_version(id),
  PRIMARY KEY (aggregate_id, level_id, division_id)
) WITHOUT ROWID;
CREATE TABLE collection_member (
  collection_id TEXT NOT NULL REFERENCES collection(id),
  target_type   TEXT NOT NULL REFERENCES ref_target_type(code),
  target_id     TEXT NOT NULL,
  position      INTEGER,
  PRIMARY KEY (collection_id, target_type, target_id)
) WITHOUT ROWID;

-- Millésimes (SDMX versioning, ADR 0007)
CREATE TABLE data_release (
  id              TEXT PRIMARY KEY,           -- '1001@1.0.0'
  aggregate_id    INTEGER NOT NULL REFERENCES aggregate(id),
  version         TEXT NOT NULL,              -- SemVer de la donnée : 1.0.0, 1.1.0 (révision), 2.0.0 (rupture)
  released_at     TEXT NOT NULL,
  kind            TEXT NOT NULL CHECK (kind IN ('initiale','revision','correction','restructuration')),
  notes           TEXT,
  run_id          TEXT REFERENCES etl_run(id),
  r2_parquet_key  TEXT,                       -- export complet immuable de ce millésime
  content_sha256  TEXT NOT NULL,              -- empreinte des observations : un rechargement identique ne crée pas de millésime
  doi             TEXT,                       -- DOI Zenodo (phase 2)
  is_current      INTEGER NOT NULL DEFAULT 0 CHECK (is_current IN (0,1)),
  UNIQUE (aggregate_id, version)
);
CREATE UNIQUE INDEX data_release_current ON data_release(aggregate_id) WHERE is_current = 1;

CREATE TABLE release_calendar (
  id              INTEGER PRIMARY KEY,
  operation_id    TEXT REFERENCES operation(id),
  aggregate_id    INTEGER REFERENCES aggregate(id),
  planned_date    TEXT NOT NULL,
  ref_period_start TEXT, ref_period_end TEXT,
  status          TEXT NOT NULL DEFAULT 'prevu' CHECK (status IN ('prevu','publie','reporte','annule'))
);

-- Statuts SDMX (CL_OBS_STATUS v2.3, CL_CONF_STATUS) — semés depuis catalog/vocabulaires.yml
CREATE TABLE obs_status (code TEXT PRIMARY KEY, label TEXT NOT NULL, priority INTEGER NOT NULL);
CREATE TABLE conf_status (code TEXT PRIMARY KEY, label TEXT NOT NULL);

CREATE TABLE note (
  id    INTEGER PRIMARY KEY,
  kind  TEXT NOT NULL REFERENCES ref_note_kind(code),
  body  TEXT NOT NULL
);
CREATE TABLE note_link (                      -- une note peut viser plusieurs cibles et plusieurs restrictions
  id           INTEGER PRIMARY KEY,
  note_id      INTEGER NOT NULL REFERENCES note(id),
  target_type  TEXT NOT NULL REFERENCES ref_target_type(code),
  target_id    TEXT NOT NULL,                 -- observation : 'series_id|unit_id|period' (series_id global, ADR 0004)
  period_start TEXT, period_end TEXT, unit_id TEXT   -- restriction facultative
);
CREATE INDEX note_link_target ON note_link(target_type, target_id);

-- ───────────────────────────── Périodes historiques (rapport 05) ─────────────────────────────

CREATE TABLE historical_period (
  id          TEXT PRIMARY KEY,               -- 'per_04_congo_belge'
  parent_id   TEXT REFERENCES historical_period(id),
  kind        TEXT NOT NULL CHECK (kind IN ('axe','sous_periode','thematique')),
  position    INTEGER,
  label       TEXT NOT NULL,
  edtf        TEXT NOT NULL,                  -- ISO 8601-2 (EDTF) : '1908-11-15/1960-06-30'
  start_min   REAL, start_max REAL,           -- années décimales astronomiques (−999 = 1000 av. J.-C.), revue I4
  end_min     REAL, end_max   REAL,
  description TEXT,
  source      TEXT,
  CHECK (start_min IS NULL OR start_max IS NULL OR start_min <= start_max),
  CHECK (end_min IS NULL OR end_max IS NULL OR end_min <= end_max)
);

-- ───────────────────────────── Traductions (ADR 0015) ─────────────────────────────

CREATE TABLE translation (                    -- métadonnées du catalogue ; la connaissance a sa propre table
  entity      TEXT NOT NULL,                  -- 'theme','aggregate','variable','category','unit',…
  entity_id   TEXT NOT NULL,
  field       TEXT NOT NULL,                  -- 'label','title','description',…
  lang        TEXT NOT NULL,                  -- en, ln, sw-CD, ktu, lua (fr = colonnes canoniques)
  body        TEXT NOT NULL,
  status      TEXT NOT NULL DEFAULT 'a_relire' CHECK (status IN ('machine','a_relire','relu','valide')),
  source_hash TEXT NOT NULL,                  -- empreinte du texte français traduit (détecte les traductions périmées)
  translator  TEXT,
  updated_at  TEXT NOT NULL,
  PRIMARY KEY (entity, entity_id, field, lang)
) WITHOUT ROWID;

CREATE TABLE glossary (                       -- glossaire statistique multilingue
  id            TEXT PRIMARY KEY,
  term_fr       TEXT NOT NULL,
  definition_fr TEXT,
  sdmx_concept  TEXT
);
