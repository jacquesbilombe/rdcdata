// Bindings disponibles dans les tests : ceux du Worker + les migrations lues par vitest.config.ts.
import type { D1Migration } from "cloudflare:test";
import type { Env as WorkerEnv } from "../src/env";

declare global {
  namespace Cloudflare {
    // Type des exports du module principal (exports.default.fetch dans les tests).
    interface GlobalProps {
      mainModule: typeof import("../src/index");
    }
    interface Env extends WorkerEnv {
      TEST_MIGRATIONS_CATALOGUE: D1Migration[];
      TEST_MIGRATIONS_STATS: D1Migration[];
      TEST_MIGRATIONS_CONNAISSANCE: D1Migration[];
    }
  }
}
