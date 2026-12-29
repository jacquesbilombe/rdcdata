#!/usr/bin/env node
// Génère wrangler.jsonc à partir de db/databases.json (source unique de la topologie D1, ADR 0006).
// Usage : node scripts/sync-wrangler.mjs [--check]
//   --check : échoue si wrangler.jsonc n'est pas à jour (utilisé en CI).
//
// Les database_id sont des marqueurs déterministes : en local, wrangler ne s'en sert que comme nom de dossier.
// Les vrais identifiants ne seront écrits qu'au passage en staging/production, avec l'accord du porteur.
import { readFileSync, writeFileSync } from "node:fs";
import { createHash } from "node:crypto";

const topo = JSON.parse(readFileSync("db/databases.json", "utf8"));
const fakeId = (name) => {
  const h = createHash("sha256").update(name).digest("hex");
  return `${h.slice(0, 8)}-${h.slice(8, 12)}-4${h.slice(13, 16)}-8${h.slice(17, 20)}-${h.slice(20, 32)}`;
};

const config = {
  $schema: "node_modules/wrangler/config-schema.json",
  name: "rdcdata-api",
  main: "apps/api/src/index.ts",
  compatibility_date: "2026-12-01",
  observability: { enabled: true },
  d1_databases: topo.physiques
    .filter((d) => d.active)
    .map((d) => ({
      binding: d.binding,
      database_name: topo.prefixe + d.nom,
      database_id: fakeId(topo.prefixe + d.nom),
      migrations_dir: `db/migrations/${d.schema}`,
    })),
  r2_buckets: [
    { binding: "BRUT", bucket_name: "rdcdata-brut" },
    { binding: "DONNEES", bucket_name: "rdcdata-donnees" },
  ],
  vars: {
    // Base logique → binding D1 (ex. "population" → "DB_STATS") : l'API route chaque agrégat sans code en dur.
    BASES: JSON.stringify(
      Object.fromEntries(
        Object.entries(topo.logiques).map(([logique, physique]) => [
          logique,
          topo.physiques.find((p) => p.nom === physique).binding,
        ]),
      ),
    ),
  },
};

const header = `// FICHIER GÉNÉRÉ par scripts/sync-wrangler.mjs depuis db/databases.json — ne pas modifier à la main.
//
// LOCAL UNIQUEMENT : les database_id sont des marqueurs, pas des bases réelles.
// Aucun \`wrangler deploy\`, \`d1 create\` ni commande \`--remote\` sans accord explicite du porteur (CLAUDE.md).
`;
const out = header + JSON.stringify(config, null, 2) + "\n";

if (process.argv.includes("--check")) {
  const current = readFileSync("wrangler.jsonc", "utf8");
  if (current !== out) {
    console.error("wrangler.jsonc n'est pas à jour : lancer `npm run db:sync`.");
    process.exit(1);
  }
  console.log("wrangler.jsonc à jour.");
} else {
  writeFileSync("wrangler.jsonc", out);
  console.log(`wrangler.jsonc généré : ${config.d1_databases.length} bases D1, ${config.r2_buckets.length} buckets R2.`);
}
