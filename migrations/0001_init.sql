-- Esquema mínimo do rdcdata.org.
-- O mesmo esquema é aplicado a cada banco D1 temático (population, health, economy):
-- um banco por tema, para ficar longe do limite de 10 GB por banco.

-- Um dataset = uma publicação de uma fonte (com licença e data próprias).
CREATE TABLE datasets (
  id              TEXT PRIMARY KEY,           -- ex.: 'wb-wdi', 'hdx-cod-ps-cod'
  source          TEXT NOT NULL,              -- 'world_bank' | 'hdx' | ...
  title           TEXT NOT NULL,
  landing_url     TEXT NOT NULL,              -- página pública da fonte
  api_url         TEXT,                       -- URL exata baixada
  license_id      TEXT NOT NULL,              -- ex.: 'CC-BY-4.0', 'CC-BY-IGO-3.0'
  license_url     TEXT,
  attribution     TEXT,                       -- texto de citação exigido pela licença
  reference_period TEXT,                      -- período coberto, segundo a fonte
  source_updated  TEXT,                       -- última atualização declarada pela fonte
  retrieved_at    TEXT NOT NULL,              -- quando nós baixamos (UTC, ISO 8601)
  theme           TEXT NOT NULL,              -- 'population' | 'health' | 'economy' | ...
  is_historical   INTEGER NOT NULL DEFAULT 0, -- 1 = "référence historique", fora dos indicadores atuais
  raw_object_key  TEXT,                       -- chave do arquivo bruto no R2
  notes           TEXT
);

-- Unidades administrativas (P-codes OCHA, COD-AB).
-- pcode = formato atual (ex.: 'COD.001'); legacy_pcode = formato anterior (ex.: 'CD10'),
-- ainda usado por muitas fontes e pela COD-PS 2020.
CREATE TABLE areas (
  pcode         TEXT PRIMARY KEY,
  legacy_pcode  TEXT UNIQUE,
  admin_level   INTEGER NOT NULL,             -- 0 = país, 1 = província, 2 = território/ville
  name          TEXT NOT NULL,
  parent_pcode  TEXT REFERENCES areas(pcode),
  area_sqkm     REAL,
  valid_from    TEXT,
  dataset_id    TEXT NOT NULL REFERENCES datasets(id)
);
CREATE INDEX areas_level ON areas(admin_level, parent_pcode);

CREATE TABLE indicators (
  id            TEXT PRIMARY KEY,             -- '<fonte>:<código>', ex.: 'wb:SP.POP.TOTL'
  dataset_id    TEXT NOT NULL REFERENCES datasets(id),
  source_code   TEXT NOT NULL,                -- código na fonte, ex.: 'SP.POP.TOTL'
  theme         TEXT NOT NULL,
  name_fr       TEXT,
  name_en       TEXT,
  name_ln       TEXT,                         -- lingala: a preencher por tradutores
  name_sw       TEXT,                         -- swahili: a preencher por tradutores
  unit          TEXT,
  admin_level   INTEGER NOT NULL              -- nível geográfico mais fino disponível
);

CREATE TABLE observations (
  indicator_id  TEXT NOT NULL REFERENCES indicators(id),
  pcode         TEXT NOT NULL REFERENCES areas(pcode),
  period        TEXT NOT NULL,                -- '2020', '2020-Q1', '2020-05'
  value         REAL,
  PRIMARY KEY (indicator_id, pcode, period)
) WITHOUT ROWID;
CREATE INDEX observations_area ON observations(pcode, indicator_id, period);
