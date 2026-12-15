// Saves tenders to the database through Supabase's REST interface.
// Needs SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY in the environment (never in the repository).
import type { Tender } from "./ted.ts";

export interface TenderRow {
  id: string;
  source: string;
  published_on: string;
  title: string;
  buyer: string;
  buyer_city: string | null;
  country: string;
  regions: string[];
  cpv_codes: string[];
  trade_slugs: string[];
  deadline: string | null;
  estimated_value: number | null;
  currency: string | null;
  lot_count: number;
  lot_titles: string[];
  official_url: string;
  updated_at: string;
}

/** Maps a Tender to its database row. Summaries are never touched here. */
export function toRow(t: Tender, now: Date = new Date()): TenderRow {
  return {
    id: t.id,
    source: t.source,
    published_on: t.publishedOn,
    title: t.title || "(sin título)",
    buyer: t.buyer,
    buyer_city: t.buyerCity,
    country: t.country,
    regions: t.regions,
    cpv_codes: t.cpvCodes,
    trade_slugs: t.tradeSlugs,
    deadline: t.deadline,
    estimated_value: t.estimatedValue,
    currency: t.currency,
    lot_count: t.lotCount,
    lot_titles: t.lotTitles,
    official_url: t.officialUrl,
    updated_at: now.toISOString(),
  };
}

export interface StoreConfig {
  url: string;
  serviceKey: string;
  fetchImpl?: typeof fetch;
}

export function configFromEnv(env: Record<string, string | undefined> = process.env): StoreConfig {
  const url = env.SUPABASE_URL;
  const serviceKey = env.SUPABASE_SERVICE_ROLE_KEY;
  if (!url || !serviceKey) throw new Error("SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY must be set");
  return { url: url.replace(/\/$/, ""), serviceKey };
}

async function rest(cfg: StoreConfig, path: string, init: RequestInit & { prefer?: string }) {
  const res = await (cfg.fetchImpl ?? fetch)(`${cfg.url}/rest/v1/${path}`, {
    ...init,
    headers: {
      apikey: cfg.serviceKey,
      Authorization: `Bearer ${cfg.serviceKey}`,
      "Content-Type": "application/json",
      ...(init.prefer ? { Prefer: init.prefer } : {}),
    },
  });
  const text = await res.text();
  if (!res.ok) throw new Error(`database answered ${res.status}: ${text.slice(0, 300)}`);
  return text ? JSON.parse(text) : null;
}

/** Inserts new tenders and refreshes existing ones. Returns how many were new. */
export async function upsertTenders(cfg: StoreConfig, tenders: Tender[], batchSize = 200): Promise<{ saved: number; inserted: number }> {
  if (tenders.length === 0) return { saved: 0, inserted: 0 };
  const ids = tenders.map((t) => t.id);
  const existing: { id: string }[] = [];
  for (let i = 0; i < ids.length; i += batchSize) {
    const chunk = ids.slice(i, i + batchSize).map((id) => `"${id}"`).join(",");
    existing.push(...((await rest(cfg, `tenders?select=id&id=in.(${encodeURIComponent(chunk)})`, { method: "GET" })) ?? []));
  }
  const known = new Set(existing.map((r) => r.id));
  for (let i = 0; i < tenders.length; i += batchSize) {
    const rows = tenders.slice(i, i + batchSize).map((t) => toRow(t));
    await rest(cfg, "tenders?on_conflict=id", { method: "POST", body: JSON.stringify(rows), prefer: "resolution=merge-duplicates,return=minimal" });
  }
  return { saved: tenders.length, inserted: ids.filter((id) => !known.has(id)).length };
}

export async function logRun(cfg: StoreConfig, run: { source: string; started_at: string; reported?: number; fetched?: number; inserted?: number; error?: string }) {
  await rest(cfg, "ingest_runs", { method: "POST", body: JSON.stringify({ ...run, finished_at: new Date().toISOString() }), prefer: "return=minimal" });
}
