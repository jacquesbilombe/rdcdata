// Référentiel territorial (ADR 0005) : unités, codes externes, hiérarchies versionnées.
import { Env, HttpError } from "../env";
import { json, next, page } from "../http";

// Lignes D1 non typées (colonnes renvoyées telles quelles).
type Row = Record<string, any>;

export async function list(env: Env, url: URL) {
  const { limit, offset } = page(url, 100, 1000);
  const level = url.searchParams.get("level");
  const division = url.searchParams.get("division");
  const parent = url.searchParams.get("parent");
  // Recherche littérale : % et _ ne sont pas des jokers pour l'utilisateur.
  const q = url.searchParams.get("q")?.replace(/[\\%_]/g, (c) => "\\" + c) || null;
  const rows = await env.DB_CATALOGUE.prepare(
    `SELECT u.id, u.name, u.kind, m.level_id AS level, m.division_id AS division, m.parent_id AS parent, u.area_km2
     FROM unit u JOIN unit_membership m ON m.unit_id = u.id
     WHERE (?1 IS NULL OR m.level_id = ?1) AND (?2 IS NULL OR m.division_id = ?2)
       AND (?3 IS NULL OR m.parent_id = ?3)
       AND (?4 IS NULL OR u.name LIKE '%' || ?4 || '%' ESCAPE '\\' OR u.id IN
            (SELECT unit_id FROM unit_name WHERE name LIKE '%' || ?4 || '%' ESCAPE '\\'))
     ORDER BY m.division_id, m.level_id, u.name, u.id
     LIMIT ?5 OFFSET ?6`,
  )
    .bind(level, division, parent, q, limit, offset)
    .all();
  return json({ count: rows.results.length, next: next(url, rows.results.length, limit, offset), units: rows.results });
}

export async function detail(env: Env, id: string) {
  const c = env.DB_CATALOGUE;
  const [unit, codes, names, memberships, children] = await c.batch<Row>([
    c.prepare(`SELECT * FROM unit WHERE id = ?1`).bind(id),
    c.prepare(`SELECT system, code, valid_from, valid_to, source_id, source_version FROM unit_code WHERE unit_id = ?1`).bind(id),
    c.prepare(
      `SELECT lang, name, name_type, valid_from, valid_to FROM unit_name WHERE unit_id = ?1 AND pejorative = 0`,
    ).bind(id),
    c.prepare(
      `SELECT m.division_id AS division, m.level_id AS level, m.parent_id AS parent, p.name AS parent_name
       FROM unit_membership m LEFT JOIN unit p ON p.id = m.parent_id WHERE m.unit_id = ?1`,
    ).bind(id),
    c.prepare(
      `SELECT division_id AS division, level_id AS level, count(*) AS n FROM unit_membership WHERE parent_id = ?1
       GROUP BY division_id, level_id`,
    ).bind(id),
  ]);
  if (!unit.results.length) throw new HttpError(404, `unité territoriale inconnue : ${id}`);
  return json({
    ...unit.results[0],
    codes: codes.results,
    names: names.results,
    memberships: memberships.results,
    children: children.results,
  });
}

/**
 * Résolution d'un code externe (P-code, ISO 3166, M49…) vers l'identifiant interne.
 * Par défaut, seules les attributions en vigueur ; `?all=true` donne aussi les attributions closes.
 */
export async function resolve(env: Env, url: URL) {
  const system = url.searchParams.get("system");
  const code = url.searchParams.get("code");
  if (!system || !code) throw new HttpError(400, "paramètres requis : system et code");
  const all = url.searchParams.get("all") === "true" ? 1 : 0;
  const rows = await env.DB_CATALOGUE.prepare(
    `SELECT c.unit_id AS id, u.name, c.system, c.code, c.valid_from, c.valid_to
     FROM unit_code c JOIN unit u ON u.id = c.unit_id
     WHERE c.system = ?1 AND c.code = ?2 AND (?3 = 1 OR c.valid_to IS NULL)
     ORDER BY c.valid_from DESC`,
  )
    .bind(system, code, all)
    .all();
  if (!rows.results.length) throw new HttpError(404, `code ${system}:${code} inconnu`);
  return json(rows.results);
}

export async function systems(env: Env) {
  const rows = await env.DB_CATALOGUE.prepare(
    `SELECT system, count(*) AS codes FROM unit_code GROUP BY system ORDER BY system`,
  ).all();
  return json(rows.results);
}
