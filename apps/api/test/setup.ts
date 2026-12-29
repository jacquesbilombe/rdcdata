// Applique les migrations puis charge un jeu de données minimal (ordre des clés étrangères respecté).
import { applyD1Migrations } from "cloudflare:test";
import { env } from "cloudflare:workers";
import { CATALOGUE, CONNAISSANCE, STATS } from "./fixtures";

const run = (db: D1Database, statements: string[]) => db.batch(statements.map((s) => db.prepare(s)));

await applyD1Migrations(env.DB_CATALOGUE, env.TEST_MIGRATIONS_CATALOGUE);
await applyD1Migrations(env.DB_STATS, env.TEST_MIGRATIONS_STATS);
await applyD1Migrations(env.DB_HISTOIRE, env.TEST_MIGRATIONS_STATS);
await applyD1Migrations(env.DB_CONNAISSANCE, env.TEST_MIGRATIONS_CONNAISSANCE);
await run(env.DB_CATALOGUE, CATALOGUE);
await run(env.DB_STATS, STATS);
await run(env.DB_CONNAISSANCE, CONNAISSANCE);
