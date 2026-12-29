// Tests d'intégration de l'API v1 (runtime Workers, D1 locales isolées).
import { exports } from "cloudflare:workers";
import { describe, expect, it } from "vitest";

const get = (path: string) => exports.default.fetch(new Request(`http://api.test${path}`));
const body = async (path: string, status = 200) => {
  const r = await get(path);
  expect(r.status, path).toBe(status);
  return r.json() as Promise<any>;
};

describe("index et erreurs", () => {
  it("décrit l'API à la racine", async () => {
    const b = await body("/");
    expect(b.version).toBe("v1");
    expect(b.endpoints.data).toContain("/v1/aggregates/{id}/data");
  });
  it("renvoie 404 en JSON sur un chemin inconnu", async () => {
    const b = await body("/v1/nimporte", 404);
    expect(b.error.status).toBe(404);
  });
  it("refuse les méthodes d'écriture", async () => {
    const r = await exports.default.fetch(new Request("http://api.test/v1/themes", { method: "POST" }));
    expect(r.status).toBe(405);
  });
  it("refuse une langue non prise en charge", async () => {
    await body("/v1/themes?lang=de", 400);
  });
});

describe("thèmes", () => {
  it("liste les 25 domaines", async () => {
    const b = await body("/v1/themes?level=1");
    expect(b).toHaveLength(25);
    expect(b.map((t: any) => t.id)).toContain("histoire");
  });
  it("donne la fiche d'un thème avec ses agrégats", async () => {
    const b = await body("/v1/themes/population.structure.age-sexe");
    expect(b.aggregates.map((a: any) => a.id)).toContain(1001);
  });
});

describe("agrégats", () => {
  it("filtre par thème (préfixe)", async () => {
    const b = await body("/v1/aggregates?theme=population");
    expect(b.map((a: any) => a.id)).toEqual([1001]);
  });
  it("donne la fiche complète : variables, dimensions, sources, millésime", async () => {
    const b = await body("/v1/aggregates/1001");
    expect(b.dimensions.map((d: any) => d.id)).toEqual(["SEXE", "AGE"]);
    expect(b.dimensions[0].categories.map((c: any) => c.code)).toEqual(["_T", "F", "M"]);
    expect(b.sources[0].licence_id).toBeTruthy();
    expect(b.release.id).toBe("1001@1.0.0");
    expect(b.notes.length).toBeGreaterThan(0);
  });
  it("renvoie les données filtrées par catégorie avec l'attribution", async () => {
    const b = await body("/v1/aggregates/1001/data?SEXE=F");
    expect(b.count).toBe(2);
    expect(b.attribution).toBeTruthy();
    expect(b.licences[0].id).toBeTruthy();
    expect(b.observations.every((o: any) => o.SEXE === "F" && o.AGE === "_T")).toBe(true);
    expect(b.observations[0].unit_name).toBeTruthy();
  });
  it("filtre par unité et par période", async () => {
    const b = await body("/v1/aggregates/1001/data?unit=cd.prov.kinshasa&SEXE=_T&from=2020&to=2020");
    expect(b.observations).toHaveLength(1);
    expect(b.observations[0].value).toBe(14970460);
    const vide = await body("/v1/aggregates/6001/data?from=2021");
    expect(vide.count).toBe(0);
  });
  it("filtre par niveau territorial", async () => {
    const b = await body("/v1/aggregates/1001/data?level=ADM1&SEXE=_T");
    expect(b.count).toBe(2);
  });
  it("pagine avec un lien vers la suite, y compris en CSV", async () => {
    const b = await body("/v1/aggregates/1001/data?limit=3");
    expect(b.count).toBe(3);
    expect(b.next).toContain("offset=3");
    const r = await get("/v1/aggregates/1001/data?limit=3&format=csv");
    const link = r.headers.get("link") ?? "";
    expect(link).toContain('rel="next"');
    expect(link).toContain('rel="describedby"');
  });
  it("ignore un filtre vide", async () => {
    expect((await body("/v1/aggregates/1001/data?SEXE=")).count).toBe(4);
  });
  it("traduit les libellés de la taxonomie avec ?lang=en", async () => {
    const b = await body("/v1/themes?level=1&lang=en");
    expect(b.find((t: any) => t.id === "population").label).not.toBe(
      (await body("/v1/themes?level=1")).find((t: any) => t.id === "population").label,
    );
  });
  it("exporte en CSV", async () => {
    const r = await get("/v1/aggregates/6001/data?format=csv");
    expect(r.headers.get("content-type")).toContain("text/csv");
    const lines = (await r.text()).trim().split("\n");
    expect(lines).toHaveLength(3);
    expect(lines[0].split(",")).toContain("value");
  });
  it("refuse une catégorie ou une variable inconnue", async () => {
    await body("/v1/aggregates/1001/data?SEXE=Z", 400);
    await body("/v1/aggregates/1001/data?variable=pib", 400);
    await body("/v1/aggregates/99999", 404);
    await body("/v1/aggregates/abc", 400);
  });
});

describe("territoires", () => {
  it("liste les provinces", async () => {
    const b = await body("/v1/territories?level=ADM1");
    expect(b.units.map((u: any) => u.id)).toEqual(["cd.prov.kinshasa", "cd.prov.kongo-central"]);
  });
  it("résout un P-code ancien vers l'identifiant interne", async () => {
    const b = await body("/v1/territories/resolve?system=pcode_v01&code=CD20");
    expect(b[0].id).toBe("cd.prov.kongo-central");
    await body("/v1/territories/resolve?system=pcode_v01&code=XX", 404);
    expect((await body("/v1/territories?q=%25")).units).toEqual([]);
  });
  it("donne la fiche d'une unité avec ses codes et ses enfants", async () => {
    const b = await body("/v1/territories/cd");
    expect(b.codes.map((c: any) => c.system)).toContain("pcode_codab_2026");
    expect(b.children[0].n).toBe(2);
  });
});

describe("métadonnées", () => {
  it("expose sources, licences, millésimes, périodes et vocabulaires", async () => {
    expect((await body("/v1/sources")).length).toBeGreaterThan(0);
    expect((await body("/v1/licences")).map((l: any) => l.id)).toContain("CC-BY-4.0");
    expect((await body("/v1/releases?aggregate=1001"))[0].id).toBe("1001@1.0.0");
    expect((await body("/v1/releases/1001@1.0.0")).run_status).toBe("succes");
    expect((await body("/v1/history/periods")).length).toBe(18);
    expect((await body("/v1/vocabularies/obs-status"))[0].code).toBe("B");
    await body("/v1/vocabularies/sqlite_master", 404);
    await body("/v1/vocabularies/constructor", 404);
    await body("/v1/themes?level=abc", 400);
    await body("/v1/releases?aggregate=abc", 400);
    await body("/v1/%E0", 400);
  });
});

describe("histoire", () => {
  it("sépare les références historiques de la statistique contemporaine", async () => {
    const b = await body("/v1/history/aggregates");
    expect(b.status).toBe("historical_reference");
    expect(b.aggregates).toEqual([]);
    const err = await body("/v1/history/aggregates/1001", 404);
    expect(err.error.message).toContain("/v1/aggregates/1001");
    expect((await body("/v1/periods")).length).toBe(18);
  });
});

describe("connaissance", () => {
  it("n'expose que les fiches publiées", async () => {
    const b = await body("/v1/knowledge/entities");
    expect(b.entities.map((e: any) => e.id).sort()).toEqual(["epidemie-test", "fleuve-congo"]);
    await body("/v1/knowledge/entities/brouillon-test", 404);
    expect((await body("/v1/knowledge/entities/fleuve-congo")).wikidata_qid).toBe("Q3503");
    expect(await body("/v1/knowledge/entities/fleuve-congo/estimates")).toEqual([]);
  });
  it("retire les unités plus fines que min_geo_level (charte éthique)", async () => {
    const est = await body("/v1/knowledge/entities/epidemie-test/estimates");
    const byId = Object.fromEntries(est.map((e: any) => [e.id, e]));
    expect(byId["est-national"].unit_id).toBe("cd");
    expect(byId["est-provincial"].unit_id).toBeNull();
    expect(byId["est-provincial"].unit_withheld).toBe(true);
    await body("/v1/knowledge/entities/fleuve-congo/autre", 404);
  });
});
