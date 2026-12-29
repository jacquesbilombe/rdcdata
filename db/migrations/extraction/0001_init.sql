-- Base D1 « extraction » : traçabilité de l'extraction documentaire (PDF, scans, archives).
-- Double extraction indépendante + comparaison + revue humaine obligatoire (rapport 10, ADR 0012).

CREATE TABLE document (
  id                 TEXT PRIMARY KEY,
  source_file_sha256 TEXT NOT NULL,       -- catalogue.source_file.sha256
  title              TEXT NOT NULL,
  kind               TEXT NOT NULL CHECK (kind IN ('pdf_natif','scan','mixte')),
  pages              INTEGER,
  language           TEXT,
  rights_note        TEXT,                -- état des droits de réutilisation
  status             TEXT NOT NULL DEFAULT 'a_traiter' CHECK (status IN
                       ('a_traiter','extrait','en_revue','valide','rejete'))
);

CREATE TABLE page (
  document_id  TEXT NOT NULL REFERENCES document(id),
  page_no      INTEGER NOT NULL,
  has_text     INTEGER NOT NULL,          -- couche texte présente ?
  image_r2_key TEXT,
  PRIMARY KEY (document_id, page_no)
);

CREATE TABLE extracted_table (
  id           TEXT PRIMARY KEY,
  document_id  TEXT NOT NULL REFERENCES document(id),
  page_no      INTEGER NOT NULL,
  table_index  INTEGER NOT NULL,
  title        TEXT,
  bbox         TEXT,                      -- 'x0,y0,x1,y1'
  target_aggregate_id INTEGER,            -- catalogue.aggregate.id visé
  status       TEXT NOT NULL DEFAULT 'extrait' CHECK (status IN
                 ('extrait','concordant','divergent','en_revue','valide','rejete'))
);

CREATE TABLE extraction_attempt (         -- une méthode appliquée à un tableau
  id           TEXT PRIMARY KEY,
  table_id     TEXT NOT NULL REFERENCES extracted_table(id),
  tool         TEXT NOT NULL,             -- 'docling','camelot','pdfplumber','tesseract','vlm:<modèle>'
  tool_version TEXT NOT NULL,
  params_json  TEXT,
  score        REAL,
  run_at       TEXT NOT NULL
);

CREATE TABLE cell (
  id           TEXT PRIMARY KEY,
  table_id     TEXT NOT NULL REFERENCES extracted_table(id),
  row_idx      INTEGER NOT NULL,
  col_idx      INTEGER NOT NULL,
  bbox         TEXT,
  crop_r2_key  TEXT,                      -- découpe d'image montrée au relecteur
  value_a      TEXT,                      -- méthode A
  value_b      TEXT,                      -- méthode B (indépendante)
  agreed       INTEGER,                   -- A = B après normalisation ?
  final_value  TEXT,
  review_status TEXT NOT NULL DEFAULT 'en_attente' CHECK (review_status IN
                  ('en_attente','approuve','corrige','rejete')),
  UNIQUE (table_id, row_idx, col_idx)
);

CREATE TABLE review (                      -- journal en ajout seul
  id           INTEGER PRIMARY KEY,
  cell_id      TEXT REFERENCES cell(id),
  table_id     TEXT REFERENCES extracted_table(id),
  reviewer     TEXT NOT NULL,             -- relecteur nommé (aucune publication sans relecteur)
  review_action TEXT NOT NULL CHECK (review_action IN ('approuver','corriger','rejeter','commenter')),
  old_value    TEXT,
  new_value    TEXT,
  note         TEXT,
  reviewed_at  TEXT NOT NULL
);

CREATE TABLE check_result (                -- contrôles arithmétiques et de plausibilité
  id          INTEGER PRIMARY KEY,
  table_id    TEXT NOT NULL REFERENCES extracted_table(id),
  check_kind  TEXT NOT NULL,              -- 'somme_lignes','somme_colonnes','total_national','bornes','evolution'
  passed      INTEGER NOT NULL,
  detail      TEXT,
  checked_at  TEXT NOT NULL
);
