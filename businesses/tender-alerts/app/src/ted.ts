// Reads public procurement notices from the EU's TED search API.
// Docs: https://docs.ted.europa.eu/api/latest/search.html (no sign-in needed).

export const TED_SEARCH_URL = "https://api.ted.europa.eu/v3/notices/search";

export const TED_FIELDS = [
  "publication-number",
  "publication-date",
  "notice-type",
  "notice-title",
  "buyer-name",
  "buyer-city",
  "place-of-performance",
  "classification-cpv",
  "deadline-receipt-tender-date-lot",
  "estimated-value-lot",
  "estimated-value-cur-lot",
  "estimated-value-proc",
  "estimated-value-cur-proc",
  "title-lot",
  "description-lot",
  "links",
];

export interface Niche {
  country: string;
  language: string;
  trades: { slug: string; name: string; cpvPrefixes: string[] }[];
  noticeTypes: string[];
}

export interface Tender {
  id: string; // TED publication number, e.g. "868293-2026"
  source: "ted";
  publishedOn: string; // YYYY-MM-DD
  title: string;
  buyer: string;
  buyerCity: string | null;
  country: string;
  regions: string[]; // NUTS codes, de-duplicated
  cpvCodes: string[]; // de-duplicated
  tradeSlugs: string[];
  deadline: string | null; // earliest lot deadline, YYYY-MM-DD
  estimatedValue: number | null; // sum of lot values
  currency: string | null;
  lotCount: number;
  lotTitles: string[];
  officialUrl: string;
}

const ymd = (s: string) => s.replaceAll("-", "").slice(0, 8);

/** Builds the TED expert query for one niche, from a start date (YYYY-MM-DD). */
export function buildQuery(niche: Niche, since: string): string {
  const prefixes = [...new Set(niche.trades.flatMap((t) => t.cpvPrefixes))];
  if (prefixes.length === 0) throw new Error("niche has no CPV prefixes");
  if (!/^\d{4}-\d{2}-\d{2}$/.test(since)) throw new Error(`bad date: ${since}`);
  const cpv = prefixes.map((p) => `classification-cpv=${p}*`).join(" OR ");
  const types = niche.noticeTypes.map((t) => `notice-type=${t}`).join(" OR ");
  return `(${cpv}) AND (${types}) AND buyer-country=${niche.country} AND publication-date>=${ymd(since)} SORT BY publication-date DESC`;
}

type Multilingual = Record<string, string[] | string> | undefined;

/** Picks text in the wanted language, then English, then whatever exists. */
export function pickText(value: Multilingual, language: string): string[] {
  if (!value || typeof value !== "object") return [];
  const chosen = value[language] ?? value["eng"] ?? Object.values(value)[0];
  if (chosen === undefined) return [];
  return (Array.isArray(chosen) ? chosen : [chosen]).map((s) => String(s).trim()).filter(Boolean);
}

const unique = <T>(xs: T[]) => [...new Set(xs)];
const dateOnly = (s: string) => s.slice(0, 10);

/** Turns one raw TED notice into our Tender shape. Returns null if unusable. */
export function normalize(raw: Record<string, any>, niche: Niche): Tender | null {
  const id = raw["publication-number"];
  const published = raw["publication-date"];
  if (typeof id !== "string" || typeof published !== "string") return null;

  const cpvCodes = unique<string>((raw["classification-cpv"] ?? []).map(String));
  const tradeSlugs = niche.trades
    .filter((t) => t.cpvPrefixes.some((p) => cpvCodes.some((c) => c.startsWith(p))))
    .map((t) => t.slug);

  const deadlines: string[] = (raw["deadline-receipt-tender-date-lot"] ?? []).map((d: string) => dateOnly(String(d))).sort();
  const values: number[] = (raw["estimated-value-lot"] ?? []).map(Number).filter((n: number) => Number.isFinite(n) && n > 0);
  const currencies = unique<string>((raw["estimated-value-cur-lot"] ?? []).map(String));
  // The procedure-level value is the buyer's own total; fall back to adding up lots.
  const procValue = Number(raw["estimated-value-proc"]);
  const procCurrency = raw["estimated-value-cur-proc"];
  const hasProc = Number.isFinite(procValue) && procValue > 0 && typeof procCurrency === "string";
  const lotsTotal = values.length && currencies.length === 1 ? Math.round(values.reduce((a, b) => a + b, 0) * 100) / 100 : null;
  const lotTitles = pickText(raw["title-lot"], niche.language);
  const title = pickText(raw["notice-title"], niche.language)[0] ?? lotTitles[0] ?? "";
  const places: string[] = (raw["place-of-performance"] ?? []).map(String);
  const html = raw.links?.html ?? {};
  const officialUrl =
    html[niche.language.toUpperCase()] ?? html["ENG"] ?? `https://ted.europa.eu/en/notice/-/detail/${id}`;

  return {
    id,
    source: "ted",
    publishedOn: dateOnly(published),
    title,
    buyer: pickText(raw["buyer-name"], niche.language)[0] ?? "",
    buyerCity: pickText(raw["buyer-city"], niche.language)[0] ?? null,
    country: niche.country,
    // Keep real NUTS region codes only; TED also sends markers such as "anyw".
    regions: unique(places.filter((p) => p !== niche.country && /^[A-Z]{2}[0-9A-Z]{1,3}$/.test(p))),
    cpvCodes,
    tradeSlugs,
    deadline: deadlines[0] ?? null,
    // A lot total is only meaningful when every lot uses the same currency.
    estimatedValue: hasProc ? procValue : lotsTotal,
    currency: hasProc ? procCurrency : lotsTotal !== null ? currencies[0] : null,
    lotCount: Math.max(lotTitles.length, deadlines.length, values.length, 1),
    lotTitles,
    officialUrl,
  };
}

const sleep = (ms: number) => new Promise((r) => setTimeout(r, ms));

export interface FetchOptions {
  pageSize?: number;
  maxPages?: number;
  delayMs?: number; // pause between requests; TED drops rapid bursts
  retries?: number;
  fetchImpl?: typeof fetch;
}

async function postWithRetry(body: unknown, opts: Required<Pick<FetchOptions, "retries" | "delayMs">> & { fetchImpl: typeof fetch }) {
  let lastError: unknown;
  for (let attempt = 0; attempt <= opts.retries; attempt++) {
    try {
      const res = await opts.fetchImpl(TED_SEARCH_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body),
      });
      const text = await res.text();
      if (!res.ok) throw new Error(`TED answered ${res.status}: ${text.slice(0, 200)}`);
      if (!text.trim()) throw new Error("TED answered with an empty body");
      return JSON.parse(text);
    } catch (err) {
      lastError = err;
      if (attempt < opts.retries) await sleep(opts.delayMs * 2 ** (attempt + 1));
    }
  }
  throw lastError;
}

/** Fetches every matching notice since a date, page by page. */
export async function fetchTenders(niche: Niche, since: string, options: FetchOptions = {}): Promise<{ tenders: Tender[]; total: number; skipped: number }> {
  const { pageSize = 100, maxPages = 20, delayMs = 1100, retries = 3, fetchImpl = fetch } = options;
  const query = buildQuery(niche, since);
  const byId = new Map<string, Tender>();
  let total = 0;
  let skipped = 0;
  for (let page = 1; page <= maxPages; page++) {
    const data = await postWithRetry({ query, fields: TED_FIELDS, limit: pageSize, page }, { retries, delayMs, fetchImpl });
    const notices: Record<string, any>[] = data.notices ?? [];
    total = data.totalNoticeCount ?? total;
    for (const raw of notices) {
      const t = normalize(raw, niche);
      if (t) byId.set(t.id, t);
      else skipped++;
    }
    if (notices.length < pageSize || byId.size + skipped >= total) break;
    await sleep(delayMs);
  }
  return { tenders: [...byId.values()], total, skipped };
}
