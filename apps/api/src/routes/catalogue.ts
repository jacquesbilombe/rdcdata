// Métadonnées : thèmes, sources, licences, millésimes, périodes historiques, vocabulaires.
import { Env, HttpError } from "../env";
import { intParam, json, lang } from "../http";

// Lignes D1 non typées (colonnes renvoyées telles quelles).
type Row = Record<string, any>;

/** Libellé traduit si disponible (table translation), sinon colonne canonique en français. */
const tr = (entity: string, alias: string, field: string, col: string) =>
  `COALESCE((SELECT body FROM translation WHERE entity = '${entity}' AND entity_id = CAST(${alias}.id AS TEXT)
     AND field = '${field}' AND lang = ?1), ${alias}.${col})`;

export async function themes(env: Env, url: URL) {
  const l = lang(url);
  const level = intParam(url, "level");
  const parent = url.searchParams.get("parent");
  const rows = await env.DB_CATALOGUE.prepare(
    `SELECT t.id, t.parent_id, t.level, ${tr("theme", "t", "label", "label")} AS label, t.db_name, t.status,
            t.sensitive, t.is_historical,
            (SELECT group_concat(layer) FROM theme_layer WHERE theme_id = t.id) AS layers,
            (SELECT count(*) FROM aggregate_theme a WHERE a.theme_id = t.id) AS aggregates
     FROM theme t
     WHERE (?2 IS NULL OR t.level = ?2) AND (?3 IS NULL OR t.parent_id = ?3)
     ORDER BY t.level, t.parent_id, t.position`,
  )
    .bind(l, level, parent)
    .all();
  return json(rows.results.map((r) => ({ ...r, layers: r.layers ? String(r.layers).split(",") : [] })));
}

export async function theme(env: Env, url: URL, id: string) {
  const l = lang(url);
  const [t, children, aggregates, sdg] = await env.DB_CATALOGUE.batch<Row>([
    env.DB_CATALOGUE.prepare(
      `SELECT t.*, ${tr("theme", "t", "label", "label")} AS label FROM theme t WHERE t.id = ?2`,
    ).bind(l, id),
    env.DB_CATALOGUE.prepare(
      `SELECT t.id, ${tr("theme", "t", "label", "label")} AS label, t.level, t.status FROM theme t
       WHERE t.parent_id = ?2 ORDER BY t.position`,
    ).bind(l, id),
    env.DB_CATALOGUE.prepare(
      `SELECT a.id, ${tr("aggregate", "a", "title", "title")} AS title, x.role, a.is_historical FROM aggregate_theme x
       JOIN aggregate a ON a.id = x.aggregate_id WHERE x.theme_id = ?2 ORDER BY x.role DESC, a.id`,
    ).bind(l, id),
    env.DB_CATALOGUE.prepare(`SELECT target FROM theme_sdg WHERE theme_id = ?1`).bind(id),
  ]);
  if (!t.results.length) throw new HttpError(404, `thème inconnu : ${id}`);
  return json({
    ...t.results[0],
    sdg_targets: sdg.results.map((r) => r.target),
    children: children.results,
    aggregates: aggregates.results,
  });
}

export async function sources(env: Env) {
  const rows = await env.DB_CATALOGUE.prepare(
    `SELECT s.id, s.title, s.producer_id, s.distributor_id, s.citation, s.attribution, s.landing_url,
            s.licence_id, l.name AS licence_name, l.url AS licence_url, s.source_type, s.nature, s.status
     FROM source s JOIN licence l ON l.id = s.licence_id ORDER BY s.id`,
  ).all();
  return json(rows.results);
}

export async function source(env: Env, id: string) {
  const [s, files, aggs] = await env.DB_CATALOGUE.batch<Row>([
    env.DB_CATALOGUE.prepare(
      `SELECT s.*, l.name AS licence_name, l.url AS licence_url, l.redistribution
       FROM source s JOIN licence l ON l.id = s.licence_id WHERE s.id = ?1`,
    ).bind(id),
    env.DB_CATALOGUE.prepare(
      `SELECT sha256, url, bytes, media_type, retrieved_at FROM source_file WHERE source_id = ?1
       ORDER BY retrieved_at DESC`,
    ).bind(id),
    env.DB_CATALOGUE.prepare(
      `SELECT a.id, a.title, x.role FROM aggregate_source x JOIN aggregate a ON a.id = x.aggregate_id
       WHERE x.source_id = ?1 ORDER BY a.id`,
    ).bind(id),
  ]);
  if (!s.results.length) throw new HttpError(404, `source inconnue : ${id}`);
  return json({ ...s.results[0], files: files.results, aggregates: aggs.results });
}

export async function licences(env: Env) {
  return json((await env.DB_CATALOGUE.prepare(`SELECT * FROM licence ORDER BY id`).all()).results);
}

export async function releases(env: Env, url: URL) {
  const agg = intParam(url, "aggregate");
  const rows = await env.DB_CATALOGUE.prepare(
    `SELECT id, aggregate_id, version, released_at, kind, is_current, content_sha256, r2_parquet_key
     FROM data_release WHERE (?1 IS NULL OR aggregate_id = ?1) ORDER BY aggregate_id, released_at DESC`,
  )
    .bind(agg)
    .all();
  return json(rows.results);
}

export async function release(env: Env, id: string) {
  const r = await env.DB_CATALOGUE.prepare(
    `SELECT r.*, e.started_at AS run_started_at, e.git_commit, e.status AS run_status
     FROM data_release r LEFT JOIN etl_run e ON e.id = r.run_id WHERE r.id = ?1`,
  )
    .bind(id)
    .first();
  if (!r) throw new HttpError(404, `millésime inconnu : ${id}`);
  const inputs = await env.DB_CATALOGUE.prepare(
    `SELECT f.sha256, f.source_id, f.url, f.retrieved_at FROM etl_run_input i
     JOIN source_file f ON f.sha256 = i.source_file_sha256 WHERE i.run_id = ?1`,
  )
    .bind(r.run_id)
    .all();
  return json({ ...r, inputs: inputs.results });
}

export async function periods(env: Env) {
  const rows = await env.DB_CATALOGUE.prepare(
    `SELECT id, parent_id, kind, position, label, edtf, start_min, start_max, end_min, end_max, source
     FROM historical_period ORDER BY coalesce(start_max, start_min, -1e9), position`,
  ).all();
  return json(rows.results);
}

// Vocabulaires exposés (liste blanche : le nom devient un nom de table).
const VOCABULARIES: Record<string, string> = {
  "obs-status": "SELECT code, label, priority FROM obs_status ORDER BY priority",
  "conf-status": "SELECT code, label FROM conf_status ORDER BY code",
  "data-nature": "SELECT code, label, description, requires_uncertainty FROM ref_data_nature ORDER BY position",
  "source-type": "SELECT code, label, description FROM ref_source_type ORDER BY position",
  periodicity: "SELECT code, label, description FROM ref_periodicity ORDER BY position",
  "unit-kind": "SELECT code, label, description, id_prefix FROM ref_unit_kind ORDER BY position",
  "territorial-level": "SELECT id, name, family, rank FROM territorial_level ORDER BY rank",
  "unit-of-measure": "SELECT id, label, symbol FROM unit_of_measure ORDER BY id",
  "note-kind": "SELECT code, label, description FROM ref_note_kind ORDER BY position",
};

export async function vocabulary(env: Env, name: string | undefined) {
  if (!name) return json(Object.keys(VOCABULARIES));
  const sql = Object.hasOwn(VOCABULARIES, name) ? VOCABULARIES[name] : undefined;
  if (!sql) throw new HttpError(404, `vocabulaire inconnu : ${name} (voir /v1/vocabularies)`);
  return json((await env.DB_CATALOGUE.prepare(sql).all()).results);
}
