// Agrégats (tableaux) : liste, fiche complète et données.
import { Env, HttpError, physicalDb } from "../env";
import { csv, intParam, json, lang, next, page } from "../http";

// Lignes D1 non typées (colonnes renvoyées telles quelles).
type Row = Record<string, any>;

const SERIES_FACTOR = 10_000_000; // id de série = agrégat × 10 000 000 + n (ADR 0004)

const title = `COALESCE((SELECT body FROM translation WHERE entity = 'aggregate' AND entity_id = CAST(a.id AS TEXT)
  AND field = 'title' AND lang = ?1), a.title)`;

// Les couches ne se mélangent pas (ADR 0003, 0019) : /v1/aggregates ne sert que la statistique contemporaine,
// /v1/history/aggregates que les références historiques, dont chaque réponse porte ce statut.
const HISTORICAL = { status: "historical_reference" };

export async function list(env: Env, url: URL, historical = false) {
  const l = lang(url);
  const theme = url.searchParams.get("theme");
  const db = url.searchParams.get("db");
  const rows = await env.DB_CATALOGUE.prepare(
    `SELECT a.id, a.code, ${title} AS title, a.db_name, a.periodicity, a.nature, a.is_historical, a.status,
            (SELECT theme_id FROM aggregate_theme WHERE aggregate_id = a.id AND role = 'principal') AS theme,
            r.id AS current_release, r.released_at
     FROM aggregate a LEFT JOIN data_release r ON r.aggregate_id = a.id AND r.is_current = 1
     WHERE (?2 IS NULL OR EXISTS (SELECT 1 FROM aggregate_theme x WHERE x.aggregate_id = a.id
                                  AND (x.theme_id = ?2 OR x.theme_id LIKE ?2 || '.%')))
       AND (?3 IS NULL OR a.db_name = ?3) AND a.is_historical = ?4
     ORDER BY a.id`,
  )
    .bind(l, theme, db, historical ? 1 : 0)
    .all();
  return json(historical ? { ...HISTORICAL, aggregates: rows.results } : rows.results);
}

interface Source {
  id: string;
  attribution: string;
  licence_id: string;
  licence_name: string;
  licence_url: string | null;
  redistribution: string;
}

interface AggregateMeta {
  id: number;
  db_name: string;
  is_historical: number;
  title: string;
  [k: string]: unknown;
}

async function meta(env: Env, l: string, id: number) {
  const c = env.DB_CATALOGUE;
  const [agg, themes, variables, dims, cats, levels, sources, notes, rel] = await c.batch<Row>([
    c.prepare(`SELECT a.*, ${title} AS title FROM aggregate a WHERE a.id = ?2`).bind(l, id),
    c.prepare(
      `SELECT x.theme_id AS id, t.label, x.role FROM aggregate_theme x JOIN theme t ON t.id = x.theme_id
       WHERE x.aggregate_id = ?1 ORDER BY x.role DESC`,
    ).bind(id),
    c.prepare(
      `SELECT v.id, v.code, v.name, v.definition, v.unit_id, u.label AS unit_label, u.symbol AS unit_symbol,
              v.unit_mult, COALESCE(x.decimals, v.decimals) AS decimals, v.value_type,
              v.additive_territory, v.additive_categories
       FROM aggregate_variable x JOIN variable v ON v.id = x.variable_id
       JOIN unit_of_measure u ON u.id = v.unit_id WHERE x.aggregate_id = ?1 ORDER BY x.position`,
    ).bind(id),
    c.prepare(
      `SELECT d.dimension_id AS id, m.label, d.codelist_id, d.position FROM aggregate_dimension d
       JOIN dimension m ON m.id = d.dimension_id WHERE d.aggregate_id = ?1 ORDER BY d.position`,
    ).bind(id),
    c.prepare(
      `SELECT d.dimension_id, k.code, k.label, k.parent_code, k.is_total, k.lower_bound, k.upper_bound
       FROM aggregate_dimension d JOIN category k ON k.codelist_id = d.codelist_id
       WHERE d.aggregate_id = ?1 ORDER BY d.position, k.position`,
    ).bind(id),
    c.prepare(
      `SELECT x.level_id, l.name, x.division_id FROM aggregate_level x JOIN territorial_level l ON l.id = x.level_id
       WHERE x.aggregate_id = ?1 ORDER BY l.rank`,
    ).bind(id),
    c.prepare(
      `SELECT s.id, s.title, s.citation, s.attribution, s.landing_url, s.licence_id, l.name AS licence_name,
              l.url AS licence_url, l.redistribution, x.role
       FROM aggregate_source x JOIN source s ON s.id = x.source_id JOIN licence l ON l.id = s.licence_id
       WHERE x.aggregate_id = ?1`,
    ).bind(id),
    c.prepare(
      `SELECT n.kind, n.body, k.period_start, k.period_end, k.unit_id FROM note_link k JOIN note n ON n.id = k.note_id
       WHERE k.target_type = 'aggregate' AND k.target_id = ?1 ORDER BY n.id`,
    ).bind(String(id)), // D1 lie les nombres JS en REAL : CAST(1001 AS TEXT) donnerait '1001.0'
    c.prepare(
      `SELECT id, version, released_at, kind, r2_parquet_key FROM data_release WHERE aggregate_id = ?1 AND is_current = 1`,
    ).bind(id),
  ]);
  if (!agg.results.length) throw new HttpError(404, `agrégat inconnu : ${id}`);
  const dimensions = dims.results.map((d) => ({
    ...d,
    categories: cats.results.filter((k) => k.dimension_id === d.id).map(({ dimension_id, ...k }) => k),
  }));
  return {
    aggregate: agg.results[0] as AggregateMeta,
    themes: themes.results,
    variables: variables.results as { id: number; code: string }[],
    dimensions: dimensions as { id: string; categories: { code: string }[] }[],
    levels: levels.results,
    sources: sources.results as Source[],
    notes: notes.results,
    release: (rel.results[0] ?? null) as { id: string; version: string; r2_parquet_key: string } | null,
  };
}

/**
 * Redistribution en masse (ADR 0010, 0019) : refusée si une source n'autorise que le lien ou rien.
 * Les licences « aggregate_only » autorisent la diffusion des agrégats publiés ici.
 */
function checkRedistribution(m: { aggregate: AggregateMeta; sources: Source[] }) {
  const blocked = m.sources.filter((s) => s.redistribution === "none" || s.redistribution === "link_only");
  if (blocked.length) {
    throw new HttpError(
      403,
      `agrégat ${m.aggregate.id} : la licence de ${blocked.map((s) => s.id).join(", ")} n'autorise pas la redistribution des données ; voir la source`,
    );
  }
}

/** Accès aux exports R2 d'un agrégat : mêmes règles de licence et de couche que /data. */
export async function checkFile(env: Env, key: string) {
  const m = /^agregats\/(\d+)\//.exec(key);
  if (!m) throw new HttpError(404, "fichier introuvable");
  const meta_ = await meta(env, "fr", Number(m[1]));
  checkRedistribution(meta_);
}

/** Licences et attribution jointes à chaque réponse de données (ADR 0010). */
function licensing(sources: Source[]) {
  return {
    attribution: sources.map((s) => s.attribution).join(" ; "),
    licences: sources.map((s) => ({ source: s.id, id: s.licence_id, name: s.licence_name, url: s.licence_url })),
  };
}

function aggregateId(raw: string): number {
  const id = Number(raw);
  if (!Number.isInteger(id) || id < 1) throw new HttpError(400, `identifiant d'agrégat invalide : ${raw}`);
  return id;
}

/** Vérifie que l'agrégat est servi par la bonne branche de l'API (statistique ou histoire). */
function checkLayer(m: { aggregate: AggregateMeta }, historical: boolean) {
  const isHist = !!m.aggregate.is_historical;
  if (isHist !== historical) {
    const right = isHist ? "/v1/history/aggregates" : "/v1/aggregates";
    throw new HttpError(404, `agrégat ${m.aggregate.id} : voir ${right}/${m.aggregate.id}`);
  }
}

export async function detail(env: Env, url: URL, raw: string, historical = false) {
  const m = await meta(env, lang(url), aggregateId(raw));
  checkLayer(m, historical);
  const redistributable = !m.sources.some((s) => s.redistribution === "none" || s.redistribution === "link_only");
  const base = `${historical ? "/v1/history/aggregates" : "/v1/aggregates"}/${m.aggregate.id}`;
  return json({
    ...(historical ? HISTORICAL : {}),
    ...m,
    ...licensing(m.sources),
    links: redistributable
      ? {
          data: `${base}/data`,
          csv: `${base}/data?format=csv`,
          parquet: m.release ? `/files/${m.release.r2_parquet_key}` : null,
          full_csv: m.release ? `/files/agregats/${m.aggregate.id}/${m.release.version}/observations.csv` : null,
          datapackage: m.release ? `/files/agregats/${m.aggregate.id}/${m.release.version}/datapackage.json` : null,
        }
      : null,
  });
}

/**
 * Données d'un agrégat. Filtres :
 *   variable=code[,code]   unit=id[,id]   level=ADM1 (avec division=… si ambigu)
 *   from=2000 & to=2020 (années, bornes incluses)   <DIMENSION>=code[,code] (ex. SEXE=F,M)
 *   format=json|csv   limit / offset
 */
export async function data(env: Env, url: URL, raw: string, historical = false) {
  const id = aggregateId(raw);
  const m = await meta(env, "fr", id);
  checkLayer(m, historical);
  checkRedistribution(m);
  const { limit, offset } = page(url, 1000, 10000);
  const where: string[] = ["o.series_id BETWEEN ?1 AND ?2"];
  const params: unknown[] = [id * SERIES_FACTOR, id * SERIES_FACTOR + SERIES_FACTOR - 1];
  const bind = (v: unknown) => {
    params.push(v);
    return `?${params.length}`;
  };
  // Paramètre absent ou vide : pas de filtre.
  const list = (name: string) => {
    const v = url.searchParams.get(name)?.split(",").filter(Boolean);
    return v && v.length ? v : null;
  };

  const varByCode = new Map(m.variables.map((v) => [v.code, v]));
  const vars = list("variable");
  if (vars) {
    const unknown = vars.filter((v) => !varByCode.has(v));
    if (unknown.length) throw new HttpError(400, `variable(s) hors agrégat : ${unknown.join(", ")}`);
    where.push(`s.variable_id IN (SELECT value FROM json_each(${bind(JSON.stringify(vars.map((v) => varByCode.get(v)!.id)))}))`);
  }
  for (const d of m.dimensions) {
    const codes = list(d.id);
    if (!codes) continue;
    const known = new Set(d.categories.map((k) => k.code));
    const unknown = codes.filter((c) => !known.has(c));
    if (unknown.length) throw new HttpError(400, `catégorie(s) inconnue(s) pour ${d.id} : ${unknown.join(", ")}`);
    where.push(
      `EXISTS (SELECT 1 FROM series_dimension sd WHERE sd.series_id = s.id AND sd.dimension_id = ${bind(d.id)}
       AND sd.category_code IN (SELECT value FROM json_each(${bind(JSON.stringify(codes))})))`,
    );
  }
  let units = list("unit");
  const level = url.searchParams.get("level");
  if (level) {
    const division = url.searchParams.get("division");
    const rows = await env.DB_CATALOGUE.prepare(
      `SELECT unit_id FROM unit_membership WHERE level_id = ?1 AND (?2 IS NULL OR division_id = ?2)`,
    )
      .bind(level, division)
      .all<{ unit_id: string }>();
    const inLevel = rows.results.map((r) => r.unit_id);
    units = units ? units.filter((u) => inLevel.includes(u)) : inLevel;
  }
  if (units) where.push(`o.unit_id IN (SELECT value FROM json_each(${bind(JSON.stringify(units))}))`);
  const from = intParam(url, "from");
  const to = intParam(url, "to");
  // Une période appartient à l'année qui contient son milieu (2020-W01, qui commence le 30/12/2019, est en 2020).
  if (from !== null) where.push(`(o.period_start + o.period_end) / 2 >= ${bind(from)}`);
  if (to !== null) where.push(`(o.period_start + o.period_end) / 2 < ${bind(to + 1)}`);

  const db = physicalDb(env, m.aggregate.db_name);
  const rows = await db
    .prepare(
      `SELECT o.series_id, s.variable_id, s.series_key, o.unit_id, o.period, o.value, o.value_code, o.published_value,
              o.obs_status, o.obs_flags, o.lower_bound, o.upper_bound, o.release_id
       FROM observation o JOIN series s ON s.id = o.series_id
       WHERE ${where.join(" AND ")}
       ORDER BY s.variable_id, o.series_id, o.unit_id, o.period_start, o.period
       LIMIT ${bind(limit)} OFFSET ${bind(offset)}`,
    )
    .bind(...params)
    .all<Record<string, unknown> & { series_key: string; unit_id: string; variable_id: number }>();

  const unitIds = [...new Set(rows.results.map((r) => r.unit_id))];
  const names = unitIds.length
    ? await env.DB_CATALOGUE.prepare(`SELECT id, name FROM unit WHERE id IN (SELECT value FROM json_each(?1))`)
        .bind(JSON.stringify(unitIds))
        .all<{ id: string; name: string }>()
    : { results: [] };
  const unitName = new Map(names.results.map((u) => [u.id, u.name]));
  const varCode = new Map(m.variables.map((v) => [v.id, v.code]));
  const lic = licensing(m.sources);

  const observations = rows.results.map((r) => {
    const categories: Record<string, string> = {};
    for (const part of r.series_key ? r.series_key.split("|") : []) {
      const [k, v] = part.split("=");
      categories[k] = v;
    }
    return {
      variable: varCode.get(r.variable_id),
      series: r.series_id,
      ...categories,
      unit: r.unit_id,
      unit_name: unitName.get(r.unit_id) ?? null,
      period: r.period,
      value: r.value,
      value_code: r.value_code,
      published_value: r.published_value,
      status: r.obs_status,
      flags: r.obs_flags,
      lower_bound: r.lower_bound,
      upper_bound: r.upper_bound,
      first_release: r.release_id, // millésime où cette valeur est apparue
    };
  });

  const nextLink = next(url, observations.length, limit, offset);
  const base = `${historical ? "/v1/history/aggregates" : "/v1/aggregates"}/${id}`;
  if (url.searchParams.get("format") === "csv") {
    // Le CSV paginé signale la suite et renvoie vers la fiche (licences, attribution) par des en-têtes Link
    // (RFC 8288) ; l'export complet du millésime est sous /files/.
    const links = [`<${base}>; rel="describedby"`, ...lic.licences.filter((l) => l.url).map((l) => `<${l.url}>; rel="license"`)];
    if (nextLink) links.push(`<${nextLink}>; rel="next"`);
    return csv(observations, `rdcdata-${id}-${m.release?.version ?? "courant"}.csv`, { link: links.join(", ") });
  }
  return json({
    ...(historical ? HISTORICAL : {}),
    aggregate: { id, title: m.aggregate.title, is_historical: historical },
    release: m.release?.id ?? null,
    ...lic,
    count: observations.length,
    next: nextLink,
    full_export: m.release ? `/files/${m.release.r2_parquet_key}` : null,
    observations,
  });
}
