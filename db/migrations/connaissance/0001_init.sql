-- Base D1 « connaissance » : graphe d'entités et d'assertions sourcées, aligné sur Wikidata.
-- Couvre ce qui n'est pas une série chiffrée : personnes publiques, œuvres, peuples (patrimoine), langues,
-- traditions, plats, techniques, espèces, éléments géographiques, institutions, conflits, épidémies,
-- gouvernements, mandats, élections, événements, lieux historiques (rapports 05, 11, 12 ; ADR 0018).
-- Éthique (ADR 0016) : aucune colonne de décompte ethnique ; pas de personnes privées ; granularité
-- géographique bornée par entity.min_geo_level. Tables dans l'ordre des dépendances.

-- Vocabulaires ouverts (semés depuis catalog/vocabulaires.yml ; revue B2)
CREATE TABLE ref_entity_kind  (code TEXT PRIMARY KEY, label TEXT NOT NULL, wikidata_class TEXT, position INTEGER);
CREATE TABLE ref_measure      (code TEXT PRIMARY KEY, label TEXT NOT NULL, description TEXT);  -- morts au combat, décès excédentaires…
CREATE TABLE ref_interval_type(code TEXT PRIMARY KEY, label TEXT NOT NULL, description TEXT);  -- ic95, fourchette_source, plage_sources…
CREATE TABLE ref_perspective  (code TEXT PRIMARY KEY, label TEXT NOT NULL, description TEXT);  -- congolaise, coloniale, missionnaire…

CREATE TABLE citation (                   -- références bibliographiques (CSL-JSON)
  id            TEXT PRIMARY KEY,
  csl_json      TEXT NOT NULL,
  url           TEXT,
  licence_id    TEXT,                     -- catalogue.licence.id
  perspective   TEXT REFERENCES ref_perspective(code),   -- point de vue de la source (rapport 05)
  accessed_at   TEXT
);

-- Identifiants : slug du libellé, SANS le type (revue M11) ; homonymes : suffixe -2, -3…
CREATE TABLE entity (
  id            TEXT PRIMARY KEY,         -- 'patrice-lumumba', 'deuxieme-guerre-du-congo'
  kind          TEXT NOT NULL REFERENCES ref_entity_kind(code),
  label         TEXT NOT NULL,            -- libellé français canonique
  description   TEXT,
  wikidata_qid  TEXT UNIQUE,
  edtf          TEXT,                     -- existence / durée (EDTF ISO 8601-2)
  start_min     REAL, end_max REAL,       -- années décimales astronomiques (revue I4)
  is_historical INTEGER NOT NULL DEFAULT 0 CHECK (is_historical IN (0,1)),
  sensitivity   TEXT NOT NULL DEFAULT 'faible' CHECK (sensitivity IN ('faible','moderee','elevee','severe')),
  min_geo_level TEXT,                     -- niveau territorial le plus fin publiable (catalogue.territorial_level.id)
  status        TEXT NOT NULL DEFAULT 'brouillon' CHECK (status IN ('brouillon','relu','publie','retire')),
  entered_by    TEXT NOT NULL,            -- personne, agent ou import (revue I11)
  entry_method  TEXT NOT NULL CHECK (entry_method IN ('humain','agent','import')),
  reviewed_by   TEXT,
  reviewed_at   TEXT,
  CHECK (status NOT IN ('relu','publie') OR reviewed_by IS NOT NULL)
);
CREATE INDEX entity_kind ON entity(kind, start_min);

CREATE TABLE entity_identifier (          -- Glottolog, VIAF, MusicBrainz, UNESCO, GeoNames… (rapport 12)
  entity_id  TEXT NOT NULL REFERENCES entity(id),
  system     TEXT NOT NULL,
  value      TEXT NOT NULL,
  PRIMARY KEY (system, value, entity_id)
) WITHOUT ROWID;
CREATE INDEX entity_identifier_entity ON entity_identifier(entity_id);

CREATE TABLE entity_name (
  entity_id  TEXT NOT NULL REFERENCES entity(id),
  lang       TEXT NOT NULL,               -- BCP 47
  name       TEXT NOT NULL,
  name_type  TEXT NOT NULL CHECK (name_type IN ('prefere','endonyme','exonyme','ancien','variante')),
  pejorative INTEGER NOT NULL DEFAULT 0 CHECK (pejorative IN (0,1)),   -- exonymes péjoratifs : jamais en titre
  edtf       TEXT,
  citation_id TEXT REFERENCES citation(id),
  PRIMARY KEY (entity_id, lang, name, name_type)
) WITHOUT ROWID;

CREATE TABLE property (                   -- vocabulaire contrôlé des relations
  id            TEXT PRIMARY KEY,         -- 'occupe-fonction', 'ne-a', 'parle', 'lieu', 'acteur'
  label         TEXT NOT NULL,
  datatype      TEXT NOT NULL CHECK (datatype IN ('entity','text','quantity','edtf','unit','url')),  -- ensemble fermé
  wikidata_pid  TEXT,
  sensitive     INTEGER NOT NULL DEFAULT 0 CHECK (sensitive IN (0,1))
);

-- Assertion sourcée (≈ statement Wikidata). Les valeurs concurrentes coexistent (dates divergentes…) :
-- on ne choisit pas en silence. Les bilans humains NE sont PAS des claims : table `estimate`.
CREATE TABLE claim (
  id             TEXT PRIMARY KEY,
  entity_id      TEXT NOT NULL REFERENCES entity(id),
  property_id    TEXT NOT NULL REFERENCES property(id),
  value_entity   TEXT REFERENCES entity(id),
  value_text     TEXT,
  value_number   REAL,
  value_unit     TEXT,                    -- catalogue.unit_of_measure.id
  value_edtf     TEXT,
  unit_id        TEXT,                    -- lien territorial (catalogue.unit.id), borné par min_geo_level
  start_edtf     TEXT, end_edtf TEXT,     -- validité de l'assertion (mandats, appartenance…)
  qualifiers_json TEXT,
  citation_id    TEXT REFERENCES citation(id),
  citation_locator TEXT,                  -- page, figure, cote d'archive
  rank           TEXT NOT NULL DEFAULT 'normal' CHECK (rank IN ('prefere','normal','deprecie')),
  export_cc0     INTEGER NOT NULL DEFAULT 0 CHECK (export_cc0 IN (0,1)),   -- exportable vers Wikidata (question ouverte 6)
  status         TEXT NOT NULL DEFAULT 'brouillon' CHECK (status IN ('brouillon','relu','publie','retire')),
  entered_by     TEXT NOT NULL,
  entry_method   TEXT NOT NULL CHECK (entry_method IN ('humain','agent','import')),
  reviewed_by    TEXT,
  reviewed_at    TEXT,
  CHECK (status <> 'publie' OR citation_id IS NOT NULL),   -- ADR 0018 : pas d'assertion publiée sans citation
  CHECK (status NOT IN ('relu','publie') OR reviewed_by IS NOT NULL)
);
CREATE INDEX claim_entity ON claim(entity_id, property_id);
CREATE INDEX claim_value ON claim(value_entity, property_id);
CREATE INDEX claim_unit ON claim(unit_id);

-- Bilans et estimations (rapport 11 : jamais un chiffre unique ; plusieurs bilans par événement).
CREATE TABLE estimate (
  id             TEXT PRIMARY KEY,
  entity_id      TEXT NOT NULL REFERENCES entity(id),     -- conflit, épidémie, catastrophe, famine…
  measure        TEXT NOT NULL REFERENCES ref_measure(code),
  unit_id        TEXT,                    -- territoire (catalogue.unit.id), borné par min_geo_level
  lower_value    REAL NOT NULL,
  upper_value    REAL NOT NULL,
  central_value  REAL,
  interval_type  TEXT NOT NULL REFERENCES ref_interval_type(code),
  as_of_edtf     TEXT NOT NULL,           -- date d'arrêté du bilan
  period_edtf    TEXT,                    -- période couverte
  method         TEXT NOT NULL,           -- comptage, enquête de mortalité, modèle…
  citation_id    TEXT NOT NULL REFERENCES citation(id),
  citation_locator TEXT,
  contested_by   TEXT REFERENCES estimate(id),
  is_preferred   INTEGER NOT NULL DEFAULT 0 CHECK (is_preferred IN (0,1)),
  preferred_reason TEXT,
  status         TEXT NOT NULL DEFAULT 'brouillon' CHECK (status IN ('brouillon','relu','publie','retire')),
  entered_by     TEXT NOT NULL,
  entry_method   TEXT NOT NULL CHECK (entry_method IN ('humain','agent','import')),
  reviewed_by    TEXT,
  reviewed_at    TEXT,
  CHECK (lower_value <= upper_value),
  CHECK (central_value IS NULL OR (central_value BETWEEN lower_value AND upper_value)),
  CHECK (is_preferred = 0 OR preferred_reason IS NOT NULL),
  CHECK (status NOT IN ('relu','publie') OR reviewed_by IS NOT NULL)
);
CREATE UNIQUE INDEX estimate_preferred ON estimate(entity_id, measure, COALESCE(unit_id, '')) WHERE is_preferred = 1;

CREATE TABLE claim_revision (             -- historique des assertions et bilans corrigés (revue I5)
  id           INTEGER PRIMARY KEY,
  target_table TEXT NOT NULL CHECK (target_table IN ('entity','claim','estimate')),
  target_id    TEXT NOT NULL,
  old_json     TEXT NOT NULL,             -- ligne complète avant modification
  changed_at   TEXT NOT NULL,
  changed_by   TEXT NOT NULL,
  reason       TEXT
);
CREATE INDEX claim_revision_target ON claim_revision(target_table, target_id);

CREATE TABLE entity_theme (               -- catalogue.theme.id
  entity_id TEXT NOT NULL REFERENCES entity(id),
  theme_id  TEXT NOT NULL,
  PRIMARY KEY (entity_id, theme_id)
) WITHOUT ROWID;
CREATE TABLE entity_period (              -- catalogue.historical_period.id
  entity_id TEXT NOT NULL REFERENCES entity(id),
  period_id TEXT NOT NULL,
  PRIMARY KEY (entity_id, period_id)
) WITHOUT ROWID;
CREATE TABLE entity_aggregate (           -- lien vers les séries chiffrées (catalogue.aggregate.id), rapport 12
  entity_id    TEXT NOT NULL REFERENCES entity(id),
  aggregate_id INTEGER NOT NULL,
  relation     TEXT NOT NULL,             -- 'mesure', 'contexte', 'source'
  PRIMARY KEY (entity_id, aggregate_id)
) WITHOUT ROWID;

CREATE TABLE media (                      -- hébergé seulement si CC0 ou domaine public ; sinon lien ; sons : métadonnées
  id            TEXT PRIMARY KEY,
  entity_id     TEXT NOT NULL REFERENCES entity(id),
  kind          TEXT NOT NULL CHECK (kind IN ('image','son','video','document')),
  url           TEXT NOT NULL,
  r2_key        TEXT,                     -- NULL = lien seulement
  licence_id    TEXT,                     -- NULL si seule une mention de droits existe
  rights_statement TEXT,                  -- URI rightsstatements.org
  credit        TEXT NOT NULL,
  cultural_restriction TEXT NOT NULL DEFAULT 'aucune'
                  CHECK (cultural_restriction IN ('aucune','restes-humains','objet-sacre','autre')),
  verified_by   TEXT,
  hosted        INTEGER NOT NULL DEFAULT 0 CHECK (hosted IN (0,1)),
  CHECK (licence_id IS NOT NULL OR rights_statement IS NOT NULL),
  CHECK (hosted = 0 OR licence_id IN ('CC0-1.0','LicenseRef-Domaine-public')),
  CHECK (cultural_restriction = 'aucune' OR (hosted = 0 AND r2_key IS NULL))
);

CREATE TABLE historical_place (           -- lieux historiques (Linked Places Format, rapport 05)
  id            TEXT PRIMARY KEY,
  entity_id     TEXT REFERENCES entity(id),
  geom_r2_key   TEXT,
  geom_quality  TEXT CHECK (geom_quality IN ('point_approx','zone_approx','numerisee','inconnue'))
);
CREATE TABLE place_current_unit (         -- lien vers le découpage actuel (catalogue.unit.id)
  place_id   TEXT NOT NULL REFERENCES historical_place(id),
  unit_id    TEXT NOT NULL,
  relation   TEXT NOT NULL CHECK (relation IN ('dans','chevauche','correspond')),
  PRIMARY KEY (place_id, unit_id)
) WITHOUT ROWID;

CREATE TABLE translation (                -- traductions des textes de la connaissance (revue M13)
  entity_id   TEXT NOT NULL REFERENCES entity(id),
  field       TEXT NOT NULL,              -- 'label', 'description'
  lang        TEXT NOT NULL,
  body        TEXT NOT NULL,
  status      TEXT NOT NULL DEFAULT 'a_relire' CHECK (status IN ('machine','a_relire','relu','valide')),
  source_hash TEXT NOT NULL,
  translator  TEXT,
  updated_at  TEXT NOT NULL,
  PRIMARY KEY (entity_id, field, lang)
) WITHOUT ROWID;
