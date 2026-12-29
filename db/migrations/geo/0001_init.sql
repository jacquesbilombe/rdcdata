-- Base D1 « geo » : pavage H3 des unités territoriales (rapport 04 §3.2 rec. 10).
-- Calculé dans l'ETL (point-dans-polygone, jamais cellToParent). Résolutions 5, 6, 7 ; 8 pour les villes.
CREATE TABLE unit_h3 (
  unit_id        TEXT NOT NULL,            -- catalogue.unit.id
  resolution     INTEGER NOT NULL CHECK (resolution BETWEEN 4 AND 9),
  cell           TEXT NOT NULL,            -- index H3 hexadécimal
  area_share     REAL,                     -- part de la cellule dans l'unité
  population_share REAL,                   -- part de population (WorldPop), si calculée
  PRIMARY KEY (resolution, cell, unit_id)
) WITHOUT ROWID;
CREATE INDEX unit_h3_unit ON unit_h3(unit_id, resolution);

CREATE TABLE point_feature (               -- équipements ponctuels publics (établissements de santé, écoles…)
  id            TEXT PRIMARY KEY,
  kind          TEXT NOT NULL,
  name          TEXT,
  h3_r8         TEXT NOT NULL,
  unit_id       TEXT,                      -- unité administrative de rattachement
  source_id     TEXT NOT NULL,             -- catalogue.source.id
  licence_id    TEXT NOT NULL
);
CREATE INDEX point_feature_h3 ON point_feature(h3_r8);
