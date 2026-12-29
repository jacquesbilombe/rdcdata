-- Schéma commun aux bases statistiques (base physique « stats » et base « histoire », db/databases.json).
-- Une base physique regroupe plusieurs bases LOGIQUES (population, sante, economie…) : aggregate.db_name
-- est logique, le mappage logique → physique est dans db/databases.json (revue I14, ADR 0006).
-- Les références vers le catalogue (aggregate, variable, dimension, unit, data_release, source_file) sont des
-- identifiants stables : D1 ne joint pas entre bases ; le Worker résout les libellés (ADR 0006).

-- Série = agrégat × variable × combinaison de catégories (clé SDMX).
-- id GLOBAL et stable : aggregate_id × 10 000 000 + n, alloué par l'ETL et jamais réutilisé (revue I2) :
-- une série garde son identifiant si son agrégat change de base physique.
CREATE TABLE series (
  id            INTEGER PRIMARY KEY,
  aggregate_id  INTEGER NOT NULL,
  variable_id   INTEGER NOT NULL,
  series_key    TEXT NOT NULL,          -- canonique, ordre = position de la dimension : 'SEXE=F|AGE=Y0T4' ; '' sans dimension
  UNIQUE (aggregate_id, variable_id, series_key),
  CHECK (id / 10000000 = aggregate_id)
);

CREATE TABLE series_dimension (         -- filtre par catégorie sans analyser la clé
  series_id     INTEGER NOT NULL REFERENCES series(id),
  dimension_id  TEXT NOT NULL,          -- catalogue.dimension.id (rôle : PAYS_ORIGINE, SEXE…)
  category_code TEXT NOT NULL,
  PRIMARY KEY (series_id, dimension_id)
) WITHOUT ROWID;
CREATE INDEX series_dimension_lookup ON series_dimension(dimension_id, category_code);

-- Valeur COURANTE. Les valeurs remplacées ou supprimées vont dans observation_revision (ADR 0007).
-- Grammaire des périodes (ADR 0004) : AAAA | AAAA-Sn | AAAA-Qn | AAAA-MM | AAAA-Wnn | AAAA-MM-JJ |
-- intervalle ISO 'début/fin' ; base histoire : sous-ensemble EDTF (ex. '1890~', '1780/1789').
CREATE TABLE observation (
  series_id     INTEGER NOT NULL REFERENCES series(id),
  unit_id       TEXT NOT NULL,          -- catalogue.unit.id (jamais un P-code)
  period        TEXT NOT NULL,
  period_start  REAL NOT NULL,          -- année décimale astronomique (tri et filtres de plage), calculée par l'ETL
  period_end    REAL NOT NULL,
  value         REAL,                   -- NULL si manquante ou si la variable est codée
  value_code    TEXT,                   -- variable codée : code de variable.value_codelist_id (revue I8)
  published_value TEXT,                 -- tel que publié ('...', 'X', '1 263 826') si différent
  obs_status    TEXT NOT NULL DEFAULT 'A',   -- CL_OBS_STATUS le plus prioritaire
  obs_flags     TEXT,                   -- statuts secondaires, triés, séparés par des virgules
  conf_status   TEXT NOT NULL DEFAULT 'F',   -- CL_CONF_STATUS
  lower_bound   REAL,                   -- type et niveau d'incertitude : aggregate.uncertainty_type / confidence_level
  upper_bound   REAL,
  release_id    TEXT NOT NULL,          -- catalogue.data_release.id
  source_file_sha256 TEXT,              -- provenance directe (prov:wasDerivedFrom) ; les autres via etl_run_input
  extraction_cell_id TEXT,              -- extraction.cell.id si la valeur vient d'un PDF
  comment       TEXT,                   -- SDMX COMMENT_OBS
  PRIMARY KEY (series_id, unit_id, period),
  CHECK (period_start <= period_end),
  CHECK (lower_bound IS NULL OR upper_bound IS NULL OR lower_bound <= upper_bound)
) WITHOUT ROWID;
CREATE INDEX observation_unit ON observation(unit_id, period_start);
CREATE INDEX observation_series_time ON observation(series_id, period_start);

-- Zone de préparation : l'ETL y charge un millésime complet, puis la bascule se fait en un seul lot
-- (copie des anciennes valeurs dans observation_revision, remplacement, mise à jour de load_state) — ADR 0022.
CREATE TABLE observation_staging (
  series_id INTEGER NOT NULL, unit_id TEXT NOT NULL, period TEXT NOT NULL,
  period_start REAL NOT NULL, period_end REAL NOT NULL,
  value REAL, value_code TEXT, published_value TEXT,
  obs_status TEXT NOT NULL DEFAULT 'A', obs_flags TEXT, conf_status TEXT NOT NULL DEFAULT 'F',
  lower_bound REAL, upper_bound REAL,
  release_id TEXT NOT NULL, source_file_sha256 TEXT, extraction_cell_id TEXT, comment TEXT,
  PRIMARY KEY (series_id, unit_id, period)
) WITHOUT ROWID;

CREATE TABLE observation_revision (     -- historique complet des millésimes (requêtes ?release= à venir), revue I5
  series_id INTEGER NOT NULL, unit_id TEXT NOT NULL, period TEXT NOT NULL,
  release_id    TEXT NOT NULL,          -- millésime où cette valeur était courante
  period_start REAL NOT NULL, period_end REAL NOT NULL,
  value REAL, value_code TEXT, published_value TEXT,
  obs_status TEXT, obs_flags TEXT, conf_status TEXT,
  lower_bound REAL, upper_bound REAL,
  source_file_sha256 TEXT, extraction_cell_id TEXT, comment TEXT,
  change_kind   TEXT NOT NULL CHECK (change_kind IN ('revision','suppression')),
  superseded_by TEXT NOT NULL,          -- millésime qui l'a remplacée ou supprimée
  superseded_at TEXT NOT NULL,
  PRIMARY KEY (series_id, unit_id, period, release_id)
) WITHOUT ROWID;

-- État de chargement : version globale (clé de cache) et millésime courant par agrégat.
CREATE TABLE load_state (
  id            INTEGER PRIMARY KEY CHECK (id = 1),
  version       TEXT NOT NULL,
  loaded_at     TEXT NOT NULL
);
CREATE TABLE aggregate_state (
  aggregate_id  INTEGER PRIMARY KEY,
  release_id    TEXT NOT NULL,
  loaded_at     TEXT NOT NULL
);
