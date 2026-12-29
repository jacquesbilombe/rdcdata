// Tests du Worker dans le runtime Workers (Miniflare), selon la documentation officielle :
// https://developers.cloudflare.com/workers/testing/vitest-integration/
// Stockage isolé par test ; aucune ressource Cloudflare distante n'est utilisée.
import { cloudflareTest, readD1Migrations } from "@cloudflare/vitest-plugin";
import { defineConfig } from "vitest/config";

export default defineConfig(async () => {
  const [catalogue, stats, connaissance] = await Promise.all(
    ["catalogue", "stats", "connaissance"].map((s) => readD1Migrations(`db/migrations/${s}`)),
  );
  return {
    plugins: [
      cloudflareTest({
        wrangler: { configPath: "./wrangler.jsonc" },
        miniflare: {
          bindings: {
            TEST_MIGRATIONS_CATALOGUE: catalogue,
            TEST_MIGRATIONS_STATS: stats,
            TEST_MIGRATIONS_CONNAISSANCE: connaissance,
          },
        },
      }),
    ],
    test: {
      include: ["apps/api/test/**/*.test.ts"],
      setupFiles: ["apps/api/test/setup.ts"],
    },
  };
});
