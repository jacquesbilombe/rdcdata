// Bindings du Worker (générés depuis db/databases.json par scripts/sync-wrangler.mjs).
export interface Env {
  DB_CATALOGUE: D1Database;
  DB_STATS: D1Database;
  DB_HISTOIRE: D1Database;
  DB_CONNAISSANCE: D1Database;
  BRUT: R2Bucket;
  DONNEES: R2Bucket;
  /** JSON : base logique → nom du binding D1 (ex. {"population": "DB_STATS"}). */
  BASES: string;
}

/** Base D1 physique qui héberge une base logique (ADR 0006). */
export function physicalDb(env: Env, logical: string): D1Database {
  const bindings = JSON.parse(env.BASES) as Record<string, keyof Env>;
  const name = bindings[logical];
  if (!name) throw new HttpError(500, `base logique inconnue : ${logical}`);
  return env[name] as D1Database;
}

export class HttpError extends Error {
  constructor(
    readonly status: number,
    message: string,
  ) {
    super(message);
  }
}
