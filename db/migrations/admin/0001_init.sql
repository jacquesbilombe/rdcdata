-- Base D1 « admin » : back-office (derrière Cloudflare Access), file éditoriale et audit.
CREATE TABLE ref_task_kind (code TEXT PRIMARY KEY, label TEXT NOT NULL, description TEXT);  -- revue B2, M16
CREATE TABLE person (
  id          TEXT PRIMARY KEY,            -- identité Access (courriel) côté serveur uniquement
  display_name TEXT NOT NULL,             -- jamais publié sans accord (sécurité des relecteurs, ADR 0021)
  roles       TEXT NOT NULL,               -- 'relecteur,traducteur:ln,editeur,admin'
  active      INTEGER NOT NULL DEFAULT 1
);
CREATE TABLE task (                         -- file de travail éditoriale
  id          TEXT PRIMARY KEY,
  kind        TEXT NOT NULL REFERENCES ref_task_kind(code),   -- revue_extraction, traduction, validation_ethique,
                                                               -- publication, signalement, correction
  target_type TEXT NOT NULL,
  target_id   TEXT NOT NULL,
  assignee    TEXT REFERENCES person(id),
  status      TEXT NOT NULL DEFAULT 'ouverte' CHECK (status IN ('ouverte','en_cours','terminee','annulee')),
  workflow_instance TEXT,                  -- instance Workflow en attente (waitForEvent)
  created_at  TEXT NOT NULL,
  closed_at   TEXT
);
CREATE TABLE audit_log (                    -- ajout seul
  id          INTEGER PRIMARY KEY,
  at          TEXT NOT NULL,
  actor       TEXT NOT NULL,
  action      TEXT NOT NULL,
  target_type TEXT,
  target_id   TEXT,
  detail_json TEXT
);
