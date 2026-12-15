# Lessons

Every mistake that cost time or money is recorded here once, with the rule that prevents it. Rules that apply to everyone are also written into `CLAUDE.md`; rules for one role go into that role's file under `agents/`. Read this file before starting an idea search, a build, or a launch.

How to add a lesson: date, what happened, why it happened (the real cause, not the symptom), the rule, and where the rule now lives. Add it in the same pull request as the fix. Do not delete old lessons.

## 15 Dec 2026: built for a market that was already served

**What happened.** The scout scored "niche tender alerts" 88 of 100. The owner approved it. About five hours of build work followed (fetch code, database, storage, data terms). Only then did competitor checks show Spain had free alert apps and paid ones from 9 EUR a month, and the owner found El Vínculo, which covers 35 countries with AI analysis, a free plan with email alerts and a 39 EUR tier. The idea was dropped.

**Why it happened.**
1. Competitor research was a scored line, not a gate. A weak check could be outvoted by other scores.
2. The price-gap claim used prices from one country (UK) and was applied to another (Spain). Nobody checked the launch market itself.
3. Searches were in English. Local competitors only appear in local-language searches.
4. The official free source was never tested as a competitor. TED and national portals send free email alerts themselves.
5. Free plans of paid products were not looked at. A rival's free plan did what our paid product would do.
6. Competitor comparison pages written by a vendor (Jorpex) were used as the main source. They leave out rivals.
7. Building started before the competitor check was finished, and the launch country was changed to rescue the idea when it should have been re-scored from zero.
8. The search looked for "tender alerts". The real rivals sell a wider product (a full bidding platform) that includes ours as one feature.

**Rules.**
- Competitor deep dive is a gate that must pass before the owner sees an idea. See `agents/scout.md`, "Competitor gate".
- No build task starts until the gate file exists in the business folder and the tester has challenged it. See `CLAUDE.md`, "Before anything is built".
- When new evidence breaks the reason an idea was chosen, stop and re-score it. Do not change country, trade or price to keep it alive without re-running the gate. See `CLAUDE.md`.
- A claim in a document shown to the owner must be true for the exact market it is made about, with a link. See `CLAUDE.md`.

## 15 Dec 2026: a fixed competitor count is the wrong test

**What happened.** The first version of the competitor gate required at least 10 rivals and dropped ideas with fewer than 3 paid rivals. The owner pointed out that good ideas may have few or no rivals.

**Why it happened.** The rule was written to stop a shallow search, and a number was used as a stand-in for thoroughness.

**Rule.** Measure the search, not the count: keep searching until three different searches in a row find nothing new, and record every search. With few paid rivals, show other proof that people pay for the problem. See `agents/scout.md`, "Competitor gate", point 4.
