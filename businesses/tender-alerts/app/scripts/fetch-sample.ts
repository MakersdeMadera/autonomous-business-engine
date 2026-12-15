// Live check: fetches the last 14 days for the configured niche and prints a summary.
import { readFileSync } from "node:fs";
import { fetchTenders, type Niche } from "../src/ted.ts";

const niche: Niche = JSON.parse(readFileSync(new URL("../niche.config.json", import.meta.url), "utf8"));
const since = new Date(Date.now() - 14 * 86400_000).toISOString().slice(0, 10);
const { tenders, total, skipped } = await fetchTenders(niche, since);
console.log(`since ${since}: TED reports ${total}, fetched ${tenders.length}, skipped ${skipped}`);
for (const t of niche.trades) console.log(`  ${t.slug}: ${tenders.filter((x) => x.tradeSlugs.includes(t.slug)).length}`);
const noDeadline = tenders.filter((t) => !t.deadline).length;
const noValue = tenders.filter((t) => t.estimatedValue === null).length;
const noTitle = tenders.filter((t) => !t.title).length;
console.log(`  missing deadline ${noDeadline}, missing value ${noValue}, missing title ${noTitle}`);
console.log(JSON.stringify(tenders.slice(0, 2), null, 2));
