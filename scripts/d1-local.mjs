#!/usr/bin/env node
// Applique les migrations aux bases D1 LOCALES actives (db/databases.json). Jamais --remote.
import { readFileSync } from "node:fs";
import { spawnSync } from "node:child_process";

const topo = JSON.parse(readFileSync("db/databases.json", "utf8"));
for (const d of topo.physiques.filter((x) => x.active)) {
  const name = topo.prefixe + d.nom;
  console.log(`→ ${name} (schéma ${d.schema})`);
  const r = spawnSync("npx", ["wrangler", "d1", "migrations", "apply", name, "--local"], {
    stdio: "inherit",
    env: { ...process.env, WRANGLER_SEND_METRICS: "false", CI: "true" },
  });
  if (r.status !== 0) process.exit(r.status ?? 1);
}
