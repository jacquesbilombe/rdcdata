// Couche connaissance (ADR 0018) : seules les fiches relues et publiées sont exposées.
import { Env, HttpError } from "../env";
import { json, next, page } from "../http";

// Lignes D1 non typées (colonnes renvoyées telles quelles).
type Row = Record<string, any>;

export async function entities(env: Env, url: URL) {
  const { limit, offset } = page(url, 100, 500);
  const kind = url.searchParams.get("kind");
  const rows = await env.DB_CONNAISSANCE.prepare(
    `SELECT id, kind, label, description, wikidata_qid, edtf, is_historical FROM entity
     WHERE status = 'publie' AND (?1 IS NULL OR kind = ?1) ORDER BY label LIMIT ?2 OFFSET ?3`,
  )
    .bind(kind, limit, offset)
    .all();
  return json({ count: rows.results.length, next: next(url, rows.results.length, limit, offset), entities: rows.results });
}

export type Part = "claims" | "estimates" | undefined;

export async function entity(env: Env, id: string, part: Part = undefined) {
  const c = env.DB_CONNAISSANCE;
  const [e, names, claims, estimates] = await c.batch<Row>([
    c.prepare(`SELECT id, kind, label, description, wikidata_qid, edtf, start_min, end_max, is_historical, sensitivity, min_geo_level, entry_method, reviewed_at FROM entity WHERE id = ?1 AND status = 'publie'`).bind(id),
    c.prepare(`SELECT lang, name, name_type, edtf FROM entity_name WHERE entity_id = ?1 AND pejorative = 0`).bind(id),
    c.prepare(
      `SELECT c.property_id, p.label AS property, c.value_entity, c.value_text, c.value_number, c.value_unit,
              c.value_edtf, c.unit_id, c.start_edtf, c.end_edtf, c.rank, c.citation_id, k.csl_json AS citation, k.url AS citation_url, k.perspective
       FROM claim c JOIN property p ON p.id = c.property_id LEFT JOIN citation k ON k.id = c.citation_id
       WHERE c.entity_id = ?1 AND c.status = 'publie' AND c.rank <> 'deprecie' AND p.sensitive = 0
         AND c.citation_id IS NOT NULL`,
    ).bind(id),
    c.prepare(
      `SELECT x.id, x.measure, x.unit_id, x.lower_value, x.upper_value, x.central_value, x.interval_type,
              x.as_of_edtf, x.period_edtf, x.method, x.is_preferred, x.preferred_reason, x.contested_by,
              k.csl_json AS citation, k.url AS citation_url, k.perspective
       FROM estimate x JOIN citation k ON k.id = x.citation_id
       WHERE x.entity_id = ?1 AND x.status = 'publie' ORDER BY x.measure, x.is_preferred DESC`,
    ).bind(id),
  ]);
  if (!e.results.length) throw new HttpError(404, `fiche inconnue ou non publiée : ${id}`);
  const ent = e.results[0];
  const cl = await withheldFiner(env, ent.min_geo_level, claims.results);
  const es = await withheldFiner(env, ent.min_geo_level, estimates.results);
  if (part === "claims") return json(cl);
  if (part === "estimates") return json(es);
  return json({ ...ent, names: names.results, claims: cl, estimates: es });
}

/**
 * Charte éthique (ADR 0016) : une fiche peut borner la finesse géographique publiable (`min_geo_level`).
 * Un lien vers une unité plus fine que ce niveau est retiré côté serveur (`unit_id` → null, `unit_withheld`).
 */
async function withheldFiner(env: Env, minLevel: string | null, rows: Row[]): Promise<Row[]> {
  const units = [...new Set(rows.map((r) => r.unit_id).filter(Boolean))];
  if (!minLevel || !units.length) return rows;
  const allowed = await env.DB_CATALOGUE.prepare(`SELECT rank FROM territorial_level WHERE id = ?1`)
    .bind(minLevel)
    .first<number>("rank");
  const ranks = await env.DB_CATALOGUE.prepare(
    `SELECT m.unit_id, max(l.rank) AS rank FROM unit_membership m JOIN territorial_level l ON l.id = m.level_id
     WHERE m.unit_id IN (SELECT value FROM json_each(?1)) GROUP BY m.unit_id`,
  )
    .bind(JSON.stringify(units))
    .all<{ unit_id: string; rank: number }>();
  const rank = new Map(ranks.results.map((r) => [r.unit_id, r.rank]));
  // Niveau inconnu (fiche mal renseignée) ou unité sans rang : on retire par prudence.
  return rows.map((r) =>
    r.unit_id && (allowed === null || (rank.get(r.unit_id) ?? Infinity) > allowed)
      ? { ...r, unit_id: null, unit_withheld: true }
      : r,
  );
}
