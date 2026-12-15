import { test } from "node:test";
import assert from "node:assert/strict";
import { buildQuery, normalize, pickText, fetchTenders, type Niche } from "./ted.ts";

const niche: Niche = {
  country: "ESP",
  language: "spa",
  trades: [
    { slug: "limpieza", name: "Limpieza", cpvPrefixes: ["9091"] },
    { slug: "jardineria", name: "Jardinería", cpvPrefixes: ["7731"] },
  ],
  noticeTypes: ["cn-standard"],
};

const raw = {
  "publication-number": "868293-2026",
  "publication-date": "2026-12-15+01:00",
  "notice-type": "cn-standard",
  "notice-title": { spa: ["España – Servicios de limpieza – Limpieza de edificios municipales"], eng: ["Spain – Cleaning services"] },
  "buyer-name": { spa: ["Alcaldía del Ayuntamiento de Arteixo"] },
  "buyer-city": { spa: ["Arteixo"] },
  "place-of-performance": ["ES111", "ESP", "ES111", "ESP"],
  "classification-cpv": ["90910000", "90911200", "90910000"],
  "deadline-receipt-tender-date-lot": ["2027-01-20+01:00", "2027-01-13+01:00"],
  "estimated-value-lot": ["1274947.78", "1753521.84"],
  "estimated-value-cur-lot": ["EUR"],
  "title-lot": { spa: ["Lote 1", "Lote 2"] },
  links: { html: { SPA: "https://ted.europa.eu/es/notice/-/detail/868293-2026", ENG: "https://ted.europa.eu/en/notice/-/detail/868293-2026" } },
};

test("buildQuery combines trades, type, country and date", () => {
  assert.equal(
    buildQuery(niche, "2026-12-01"),
    "(classification-cpv=9091* OR classification-cpv=7731*) AND (notice-type=cn-standard) AND buyer-country=ESP AND publication-date>=20261201 SORT BY publication-date DESC",
  );
});

test("buildQuery rejects a bad date and an empty niche", () => {
  assert.throws(() => buildQuery(niche, "01/12/2026"));
  assert.throws(() => buildQuery({ ...niche, trades: [] }, "2026-12-01"));
});

test("pickText prefers the niche language, then English, then anything", () => {
  assert.deepEqual(pickText({ spa: ["hola"], eng: ["hello"] }, "spa"), ["hola"]);
  assert.deepEqual(pickText({ eng: ["hello"], fra: ["salut"] }, "spa"), ["hello"]);
  assert.deepEqual(pickText({ fra: "salut" }, "spa"), ["salut"]);
  assert.deepEqual(pickText(undefined, "spa"), []);
});

test("normalize maps a real-shaped notice", () => {
  const t = normalize(raw, niche)!;
  assert.equal(t.id, "868293-2026");
  assert.equal(t.publishedOn, "2026-12-15");
  assert.equal(t.title, "España – Servicios de limpieza – Limpieza de edificios municipales");
  assert.equal(t.buyer, "Alcaldía del Ayuntamiento de Arteixo");
  assert.equal(t.buyerCity, "Arteixo");
  assert.deepEqual(t.regions, ["ES111"]);
  assert.deepEqual(t.cpvCodes, ["90910000", "90911200"]);
  assert.deepEqual(t.tradeSlugs, ["limpieza"]);
  assert.equal(t.deadline, "2027-01-13"); // earliest lot
  assert.equal(t.estimatedValue, 3028469.62);
  assert.equal(t.currency, "EUR");
  assert.equal(t.lotCount, 2);
  assert.equal(t.officialUrl, "https://ted.europa.eu/es/notice/-/detail/868293-2026");
});

test("normalize copes with missing optional fields", () => {
  const t = normalize({ "publication-number": "1-2026", "publication-date": "2026-12-01Z" }, niche)!;
  assert.equal(t.deadline, null);
  assert.equal(t.estimatedValue, null);
  assert.equal(t.currency, null);
  assert.equal(t.lotCount, 1);
  assert.deepEqual(t.tradeSlugs, []);
  assert.equal(t.officialUrl, "https://ted.europa.eu/en/notice/-/detail/1-2026");
});

test("normalize refuses a notice without an id, and mixed currencies give no total", () => {
  assert.equal(normalize({ "publication-date": "2026-12-01" }, niche), null);
  const t = normalize({ ...raw, "estimated-value-cur-lot": ["EUR", "USD"] }, niche)!;
  assert.equal(t.estimatedValue, null);
  assert.equal(t.currency, null);
});

test("fetchTenders pages, de-duplicates and retries an empty reply", async () => {
  const mk = (n: number) => ({ ...raw, "publication-number": `${n}-2026` });
  const replies = [
    "", // empty body, as TED sometimes sends under load
    JSON.stringify({ totalNoticeCount: 3, notices: [mk(1), mk(2)] }),
    JSON.stringify({ totalNoticeCount: 3, notices: [mk(2), mk(3)] }),
    JSON.stringify({ totalNoticeCount: 3, notices: [] }),
  ];
  let calls = 0;
  const fetchImpl = (async () => new Response(replies[calls++] ?? "{}", { status: 200 })) as typeof fetch;
  const out = await fetchTenders(niche, "2026-12-01", { pageSize: 2, delayMs: 1, fetchImpl });
  assert.deepEqual(out.tenders.map((t) => t.id).sort(), ["1-2026", "2-2026", "3-2026"]);
  assert.equal(out.total, 3);
});

test("fetchTenders gives up after its retries", async () => {
  const fetchImpl = (async () => new Response("nope", { status: 500 })) as typeof fetch;
  await assert.rejects(fetchTenders(niche, "2026-12-01", { delayMs: 1, retries: 1, fetchImpl }), /500/);
});

test("normalize prefers the procedure-level value over the lot total", () => {
  const t = normalize({ ...raw, "estimated-value-proc": "291158.84", "estimated-value-cur-proc": "EUR" }, niche)!;
  assert.equal(t.estimatedValue, 291158.84);
  assert.equal(t.currency, "EUR");
  const onlyProc = normalize({ ...raw, "estimated-value-lot": undefined, "estimated-value-cur-lot": undefined, "estimated-value-proc": "1000", "estimated-value-cur-proc": "EUR" }, niche)!;
  assert.equal(onlyProc.estimatedValue, 1000);
});

test("normalize keeps only real region codes", () => {
  const t = normalize({ ...raw, "place-of-performance": ["anyw", "ES611", "ESP", "ES611", "anyw-eea", "ES61"] }, niche)!;
  assert.deepEqual(t.regions, ["ES611", "ES61"]);
});
