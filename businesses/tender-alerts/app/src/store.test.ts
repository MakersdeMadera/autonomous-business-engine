import { test } from "node:test";
import assert from "node:assert/strict";
import { toRow, upsertTenders, configFromEnv, logRun } from "./store.ts";
import type { Tender } from "./ted.ts";

const tender = (id: string, over: Partial<Tender> = {}): Tender => ({
  id, source: "ted", publishedOn: "2026-12-15", title: "Limpieza de edificios", buyer: "Ayuntamiento", buyerCity: "Arteixo",
  country: "ESP", regions: ["ES111"], cpvCodes: ["90910000"], tradeSlugs: ["limpieza"], deadline: "2027-01-13",
  estimatedValue: 1000, currency: "EUR", lotCount: 1, lotTitles: [], officialUrl: "https://ted.europa.eu/es/notice/-/detail/" + id, ...over,
});

test("toRow maps fields and never includes a summary", () => {
  const row = toRow(tender("1-2026"), new Date("2026-12-15T10:00:00Z"));
  assert.equal(row.published_on, "2026-12-15");
  assert.equal(row.estimated_value, 1000);
  assert.equal(row.updated_at, "2026-12-15T10:00:00.000Z");
  assert.ok(!("summary" in row));
  assert.equal(toRow(tender("2-2026", { title: "" })).title, "(sin título)");
});

test("configFromEnv requires both settings and trims the URL", () => {
  assert.throws(() => configFromEnv({}));
  assert.equal(configFromEnv({ SUPABASE_URL: "https://x.supabase.co/", SUPABASE_SERVICE_ROLE_KEY: "k" }).url, "https://x.supabase.co");
});

test("upsertTenders counts new rows and sends an upsert", async () => {
  const calls: { url: string; method: string; body?: string; prefer?: string }[] = [];
  const fetchImpl = (async (url: string, init: any) => {
    calls.push({ url, method: init.method, body: init.body, prefer: init.headers.Prefer });
    if (init.method === "GET") return new Response(JSON.stringify([{ id: "1-2026" }]), { status: 200 });
    return new Response("", { status: 201 });
  }) as unknown as typeof fetch;
  const out = await upsertTenders({ url: "https://x.supabase.co", serviceKey: "k", fetchImpl }, [tender("1-2026"), tender("2-2026")]);
  assert.deepEqual(out, { saved: 2, inserted: 1 });
  assert.equal(calls.length, 2);
  assert.match(calls[1].url, /tenders\?on_conflict=id$/);
  assert.match(calls[1].prefer!, /merge-duplicates/);
  assert.equal(JSON.parse(calls[1].body!).length, 2);
});

test("upsertTenders does nothing for an empty list and surfaces database errors", async () => {
  let called = 0;
  const ok = (async () => { called++; return new Response("[]", { status: 200 }); }) as unknown as typeof fetch;
  assert.deepEqual(await upsertTenders({ url: "u", serviceKey: "k", fetchImpl: ok }, []), { saved: 0, inserted: 0 });
  assert.equal(called, 0);
  const bad = (async () => new Response("denied", { status: 401 })) as unknown as typeof fetch;
  await assert.rejects(upsertTenders({ url: "u", serviceKey: "k", fetchImpl: bad }, [tender("1-2026")]), /401/);
});

test("logRun posts a finished run", async () => {
  let body: any;
  const fetchImpl = (async (_u: string, init: any) => { body = JSON.parse(init.body); return new Response("", { status: 201 }); }) as unknown as typeof fetch;
  await logRun({ url: "u", serviceKey: "k", fetchImpl }, { source: "ted", started_at: "2026-12-15T10:00:00Z", fetched: 5 });
  assert.equal(body.source, "ted");
  assert.ok(body.finished_at);
});
