// Réponses HTTP : JSON, CSV, erreurs, pagination, langue.
import { HttpError } from "./env";

const BASE_HEADERS = {
  "access-control-allow-origin": "*",
  "cache-control": "public, max-age=300",
};

export const json = (data: unknown, status = 200) =>
  new Response(JSON.stringify(data), {
    status,
    headers: { ...BASE_HEADERS, "content-type": "application/json; charset=utf-8" },
  });

export const error = (status: number, message: string) =>
  new Response(JSON.stringify({ error: { status, message } }), {
    status,
    headers: { ...BASE_HEADERS, "content-type": "application/json; charset=utf-8", "cache-control": "no-store" },
  });

function csvCell(v: unknown): string {
  if (v === null || v === undefined) return "";
  const s = String(v);
  return /[",\n\r]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
}

export function csv(rows: Record<string, unknown>[], filename: string, extra: Record<string, string> = {}): Response {
  const cols = rows.length ? Object.keys(rows[0]) : [];
  const body = [cols.join(","), ...rows.map((r) => cols.map((c) => csvCell(r[c])).join(","))].join("\n") + "\n";
  return new Response(body, {
    headers: {
      ...BASE_HEADERS,
      "content-type": "text/csv; charset=utf-8",
      "content-disposition": `inline; filename="${filename}"`,
      ...extra,
    },
  });
}

export const LANGS = ["fr", "en", "ln", "sw-CD", "ktu", "lua"] as const;

/** Langue demandée (?lang=) ; le français est la langue canonique des colonnes. */
export function lang(url: URL): string {
  const l = url.searchParams.get("lang") ?? "fr";
  if (!(LANGS as readonly string[]).includes(l)) throw new HttpError(400, `langue non prise en charge : ${l}`);
  return l;
}

export function page(url: URL, defaultLimit = 100, maxLimit = 1000) {
  const limit = Number(url.searchParams.get("limit") ?? defaultLimit);
  const offset = Number(url.searchParams.get("offset") ?? 0);
  if (!Number.isInteger(limit) || limit < 1 || limit > maxLimit)
    throw new HttpError(400, `limit doit être un entier entre 1 et ${maxLimit}`);
  if (!Number.isInteger(offset) || offset < 0) throw new HttpError(400, "offset doit être un entier positif");
  return { limit, offset };
}

/** Lien vers la page suivante si la page courante est pleine. */
export function next(url: URL, count: number, limit: number, offset: number): string | null {
  if (count < limit) return null;
  const u = new URL(url);
  u.searchParams.set("offset", String(offset + limit));
  return u.pathname + u.search;
}

export function intParam(url: URL, name: string): number | null {
  const v = url.searchParams.get(name);
  if (v === null) return null;
  const n = Number(v);
  if (!Number.isInteger(n)) throw new HttpError(400, `${name} doit être un entier`);
  return n;
}
