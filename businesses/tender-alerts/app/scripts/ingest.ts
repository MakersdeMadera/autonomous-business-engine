// Daily job: fetch the last few days from TED and save to the database.
import { readFileSync } from "node:fs";
import { fetchTenders, type Niche } from "../src/ted.ts";
import { configFromEnv, upsertTenders, logRun } from "../src/store.ts";

const niche: Niche = JSON.parse(readFileSync(new URL("../niche.config.json", import.meta.url), "utf8"));
const days = Number(process.env.INGEST_DAYS ?? 5); // overlap covers missed runs and late corrections
const since = new Date(Date.now() - days * 86400_000).toISOString().slice(0, 10);
const cfg = configFromEnv();
const started_at = new Date().toISOString();
try {
  const { tenders, total } = await fetchTenders(niche, since);
  const { inserted } = await upsertTenders(cfg, tenders);
  await logRun(cfg, { source: "ted", started_at, reported: total, fetched: tenders.length, inserted });
  console.log(`ingest ok: reported ${total}, fetched ${tenders.length}, new ${inserted}`);
} catch (err) {
  await logRun(cfg, { source: "ted", started_at, error: String(err).slice(0, 500) }).catch(() => {});
  console.error(err);
  process.exit(1);
}
