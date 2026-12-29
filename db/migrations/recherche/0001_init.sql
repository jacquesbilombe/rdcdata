-- Base D1 « recherche » : index plein texte multilingue, ENTIÈREMENT reconstructible depuis le catalogue
-- et la base connaissance. Isolée car les bases à tables virtuelles ne se réimportent pas (rapport 02 §2.1).
CREATE VIRTUAL TABLE search_index USING fts5(
  doc_type UNINDEXED,                      -- 'theme','aggregate','variable','unit','entity'
  doc_id UNINDEXED,
  lang UNINDEXED,
  title,
  body,
  tokenize = 'unicode61 remove_diacritics 2'
);
CREATE TABLE index_state (id INTEGER PRIMARY KEY CHECK (id = 1), built_at TEXT NOT NULL, catalogue_version TEXT);
