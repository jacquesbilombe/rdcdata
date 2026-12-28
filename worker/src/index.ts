// API pública do rdcdata.org (protótipo, só local: `npm run dev`).
//
//   GET /api/themes
//   GET /api/:theme/datasets
//   GET /api/:theme/indicators
//   GET /api/:theme/indicators/:id
//   GET /api/:theme/observations?indicator=wb:SP.POP.TOTL&pcode=COD&from=2000&to=2025
//   GET /api/areas?level=1
//   GET /files/<chave R2>            (arquivos brutos e processados)

interface Env {
  DB_POPULATION: D1Database;
  DB_HEALTH: D1Database;
  DB_ECONOMY: D1Database;
  FILES: R2Bucket;
}

const THEMES = ["population", "health", "economy"] as const;
type Theme = (typeof THEMES)[number];

function db(env: Env, theme: Theme): D1Database {
  return { population: env.DB_POPULATION, health: env.DB_HEALTH, economy: env.DB_ECONOMY }[theme];
}

const json = (data: unknown, status = 200) =>
  new Response(JSON.stringify(data), {
    status,
    headers: { "content-type": "application/json; charset=utf-8", "access-control-allow-origin": "*" },
  });

export default {
  async fetch(req: Request, env: Env): Promise<Response> {
    const url = new URL(req.url);
    const parts = url.pathname.split("/").filter(Boolean).map(decodeURIComponent);
    if (req.method !== "GET") return json({ error: "method not allowed" }, 405);

    if (parts[0] === "files" && parts.length > 1) {
      const obj = await env.FILES.get(parts.slice(1).join("/"));
      if (!obj) return json({ error: "not found" }, 404);
      const headers = new Headers();
      obj.writeHttpMetadata(headers);
      headers.set("etag", obj.httpEtag);
      return new Response(obj.body, { headers });
    }

    if (parts[0] !== "api") return json({ error: "not found" }, 404);

    if (parts[1] === "themes") return json(THEMES);

    if (parts[1] === "areas") {
      // As áreas (COD-AB) são copiadas em todos os bancos temáticos; lemos de um deles.
      const level = url.searchParams.get("level");
      const stmt = level
        ? env.DB_POPULATION.prepare("SELECT * FROM areas WHERE admin_level = ?1 ORDER BY pcode").bind(Number(level))
        : env.DB_POPULATION.prepare("SELECT * FROM areas ORDER BY admin_level, pcode");
      return json((await stmt.all()).results);
    }

    const theme = parts[1] as Theme;
    if (!THEMES.includes(theme)) return json({ error: `unknown theme; use one of ${THEMES.join(", ")}` }, 404);
    const d = db(env, theme);

    switch (parts[2]) {
      case "datasets":
        return json((await d.prepare("SELECT * FROM datasets ORDER BY id").all()).results);

      case "indicators": {
        if (parts[3]) {
          const ind = await d
            .prepare(
              `SELECT i.*, d.title AS dataset_title, d.license_id, d.license_url, d.attribution,
                      d.landing_url, d.retrieved_at, d.source_updated
               FROM indicators i JOIN datasets d ON d.id = i.dataset_id WHERE i.id = ?1`,
            )
            .bind(parts[3])
            .first();
          return ind ? json(ind) : json({ error: "not found" }, 404);
        }
        return json((await d.prepare("SELECT * FROM indicators ORDER BY id").all()).results);
      }

      case "observations": {
        const indicator = url.searchParams.get("indicator");
        if (!indicator) return json({ error: "query parameter 'indicator' is required" }, 400);
        const pcode = url.searchParams.get("pcode");
        const from = url.searchParams.get("from") ?? "0000";
        const to = url.searchParams.get("to") ?? "9999";
        const rows = await d
          .prepare(
            `SELECT o.pcode, a.name AS area, o.period, o.value
             FROM observations o JOIN areas a ON a.pcode = o.pcode
             WHERE o.indicator_id = ?1 AND (?2 IS NULL OR o.pcode = ?2)
               AND o.period >= ?3 AND o.period <= ?4
             ORDER BY o.pcode, o.period`,
          )
          .bind(indicator, pcode, from, to)
          .all();
        return json(rows.results);
      }
    }
    return json({ error: "not found" }, 404);
  },
} satisfies ExportedHandler<Env>;
