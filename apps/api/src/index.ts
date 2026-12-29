// API publique de rdcdata.org — v1 (local uniquement pour l'instant : `npm run dev`). Décisions : ADR 0019.
//
// Conventions : chemins et champs en anglais (ADR 0002), contenus en français, ?lang= pour les traductions.
// Chaque réponse de données porte l'attribution des sources (ADR 0010).
import { Env, HttpError } from "./env";
import { error, json } from "./http";
import * as aggregates from "./routes/aggregates";
import * as catalogue from "./routes/catalogue";
import * as knowledge from "./routes/knowledge";
import * as territories from "./routes/territories";

const INDEX = {
  name: "rdcdata.org API",
  version: "v1",
  description: "Données ouvertes sur la République démocratique du Congo / Open data on the DR Congo",
  status: "développement (local)",
  source: "https://github.com/jacquesbilombe/rdcdata",
  documentation: "https://github.com/jacquesbilombe/rdcdata/blob/main/docs/02-architecture/api.md",
  endpoints: {
    themes: "/v1/themes?level=1&parent=&lang=fr",
    theme: "/v1/themes/{id}",
    aggregates: "/v1/aggregates?theme=population&db=",
    aggregate: "/v1/aggregates/{id}",
    data: "/v1/aggregates/{id}/data?variable=&unit=&level=ADM1&from=2000&to=2020&SEXE=F&format=json|csv",
    territories: "/v1/territories?level=ADM1&division=adm-2015&parent=&q=",
    territory: "/v1/territories/{id}",
    resolve: "/v1/territories/resolve?system=pcode_codab_2026&code=COD.001",
    code_systems: "/v1/territories/systems",
    sources: "/v1/sources",
    source: "/v1/sources/{id}",
    licences: "/v1/licences",
    releases: "/v1/releases?aggregate={id}",
    release: "/v1/releases/{id}",
    vocabularies: "/v1/vocabularies/{name}",
    periods: "/v1/periods",
    history_aggregates: "/v1/history/aggregates",
    history_aggregate: "/v1/history/aggregates/{id}",
    history_data: "/v1/history/aggregates/{id}/data",
    knowledge_entities: "/v1/knowledge/entities?kind=",
    knowledge_entity: "/v1/knowledge/entities/{id}",
    knowledge_claims: "/v1/knowledge/entities/{id}/claims",
    knowledge_estimates: "/v1/knowledge/entities/{id}/estimates",
    files: "/files/agregats/{id}/{version}/observations.parquet",
  },
};

async function route(req: Request, env: Env): Promise<Response> {
  const url = new URL(req.url);
  let p: string[];
  try {
    p = url.pathname.split("/").filter(Boolean).map(decodeURIComponent);
  } catch {
    throw new HttpError(400, "chemin mal encodé");
  }

  if (p.length === 0) return json(INDEX);

  // Fichiers publiés (exports immuables des millésimes). Les fichiers bruts ne sont pas servis ici :
  // leur redistribution dépend de la licence de chaque source (ADR 0010).
  if (p[0] === "files" && p.length > 1) {
    const key = p.slice(1).join("/");
    await aggregates.checkFile(env, key);
    const obj = await env.DONNEES.get(key);
    if (!obj) throw new HttpError(404, "fichier introuvable");
    const headers = new Headers({ "access-control-allow-origin": "*", "cache-control": "public, max-age=31536000, immutable" });
    obj.writeHttpMetadata(headers);
    headers.set("etag", obj.httpEtag);
    return new Response(obj.body, { headers });
  }

  if (p[0] !== "v1") throw new HttpError(404, "chemin inconnu (voir /)");
  if (p.length > 5) throw new HttpError(404, "chemin inconnu (voir /)");
  const [, a, b, c, d] = p;
  switch (a) {
    case "themes":
      return b ? catalogue.theme(env, url, b) : catalogue.themes(env, url);
    case "aggregates":
      if (!b) return aggregates.list(env, url);
      if (c === "data" && !d) return aggregates.data(env, url, b);
      if (!c) return aggregates.detail(env, url, b);
      break;
    case "territories":
      if (b === "resolve") return territories.resolve(env, url);
      if (b === "systems") return territories.systems(env);
      return b ? territories.detail(env, b) : territories.list(env, url);
    case "sources":
      return b ? catalogue.source(env, b) : catalogue.sources(env);
    case "licences":
      return catalogue.licences(env);
    case "releases":
      return b ? catalogue.release(env, b) : catalogue.releases(env, url);
    case "vocabularies":
      return catalogue.vocabulary(env, b);
    case "periods":
      if (!b) return catalogue.periods(env);
      break;
    case "history":
      if (b === "periods" && !c) return catalogue.periods(env);
      if (b === "aggregates") {
        if (!c) return aggregates.list(env, url, true);
        if (!d) return aggregates.detail(env, url, c, true);
        if (d === "data") return aggregates.data(env, url, c, true);
      }
      break;
    case "knowledge":
      if (b === "entities") {
        if (!c) return knowledge.entities(env, url);
        if (!d || d === "claims" || d === "estimates") return knowledge.entity(env, c, d as knowledge.Part);
      }
      break;
  }
  throw new HttpError(404, "chemin inconnu (voir /)");
}

export default {
  async fetch(req: Request, env: Env): Promise<Response> {
    if (req.method === "OPTIONS") {
      return new Response(null, {
        status: 204,
        headers: { "access-control-allow-origin": "*", "access-control-allow-methods": "GET, HEAD, OPTIONS" },
      });
    }
    if (req.method !== "GET" && req.method !== "HEAD") return error(405, "méthode non autorisée");
    try {
      return await route(req, env);
    } catch (e) {
      if (e instanceof HttpError) return error(e.status, e.message);
      console.error(e);
      return error(500, "erreur interne");
    }
  },
} satisfies ExportedHandler<Env>;
