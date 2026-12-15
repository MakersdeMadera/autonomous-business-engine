# Second idea search (task 19)

Working file for the scout. Started 15 December 2026 after tender alerts was dropped. Follows `agents/scout.md` and `LESSONS.md`.

## Step 1: earlier runners-up, first pass

A quick look before spending a full gate on each. Prices below come from one round-up page per idea, opened on 15 Dec 2026. Round-ups are leads, not sources (lesson of 15 Dec), so they are used here only to drop ideas, never to pass them.

| Idea | Old score | Rivals named on one page | Cheapest paid | Free option that monitors or alerts | First-pass result |
| --- | --- | --- | --- | --- | --- |
| AI visibility tracker | 69 | 13 (Semrush, Ahrefs, Profound, Peec, Otterly and others) | 15 USD a month (ZipTie), 29 (Otterly) | Yes (Alertmouse free plan; AthenaHQ and Gumshoe list free plans) | **Dropped.** Crowded, funded, cheap entry tiers and free plans. |
| Grant alerts | 76 | 7 (GrantWatch, Instrumentl, Candid, GrantStation and others) | 9 USD (OpenGrants), 49 a month (GrantWatch) | Yes (GrantWatch free account sends email alerts; Grants.gov is free) | **Dropped** as a general product. A single-country, single-sector version would be a new idea and needs its own gate. |
| Accessibility monitoring | 76 | 12 (axe, WAVE, Lighthouse, AudioEye, accessiBe, Siteimprove and others) | About 10 USD a month (Stark), 49 (AudioEye) | Free scanners exist for single pages; free ongoing monitoring not shown on the page | **Dropped** as a general product: large incumbents plus free scanners, and the gate's "reason to choose us" has no evidence. |
| Trademark watch | 73 | 4 (LegalZoom, Trama, Corsearch, Trademark Engine) | 160 USD a year (Trama) | None found | **Not dropped yet.** Fewest rivals and no free option on this page, but the page is from January 2024 and one page proves nothing. Needs the full gate, including official registry alerts (EUIPO, USPTO) and whether it strays into legal advice (hard filter 5). |

Sources: https://demandsage.com/ai-visibility-tools/, https://grantsights.com/blog/grantwatch-pricing, https://www.accessibilitychecker.org/blog/best-accessibility-testing-tools/, https://www.werockyourweb.com/trademark-monitoring/

## Step 2: new candidates (22 collected, collection closed)

Collected 15 Dec 2026, 17:00 UTC run. "Signal" says who described the problem: a real customer or survey counts; a blogger, vendor or developer guessing does not, and such rows need real evidence before they can go further.

| # | Candidate | Who has the problem | Signal | First thought on rivals (unchecked) |
| --- | --- | --- | --- | --- |
| 1 | Cyber Resilience Act paperwork kit for small makers of software and connected products (technical file, vulnerability handling policy, reporting steps) | Small EU manufacturers, importers, distributors of digital products | Real: ENISA survey of 194 organisations, Feb to Mar 2026, relayed by Martel. 73% asked for documentation templates; 54% have little or no understanding of conformity assessment; 57% of micro firms have nobody responsible for security. Full rules apply 11 Dec 2027 | Unknown. Must check hard filter 5 (no compliance guarantees, no legal advice) |
| 2 | Trademark watch (carried over from the first search) | Small brand owners | One 2024 round-up: 4 rivals from 160 USD a year, no free option seen | Needs the full gate, including official registry alerts |
| 3 | Chasing clients for missing tax documents | Small tax and bookkeeping firms | Weak: vendor blog paraphrasing Reddit | Unknown |
| 4 | Failed-payment follow-up | Memberships, agencies, subscription services | Weak: vendor blog citing Capterra reviews secondhand | Likely crowded (payment providers do this themselves) |
| 5 | Invoice PDFs typed into accounting by hand | Freelancers and their clients | Weak: one developer's own pain, price guessed | Likely crowded |
| 6 | Proof that database backups can actually be restored | Small software teams | Weak: one developer, price guessed | Unknown |
| 7 | Keeping the GDPR record of processing up to date | Small software projects | Weak: one developer, price guessed | Unknown |
| 8 | Missed after-hours calls and leads | Home-service firms | Weak: blogger's judgment | Likely crowded (AI receptionists) |
| 9 | Verifactu readiness for the self-employed in Spain | Spanish freelancers and small firms; news reports say many are not ready for 2027 | Real problem, reported in Spanish press | Crowded: invoicing vendors (Holded, Quipu, Sage) already sell this |
| 10 | EU AI Act transparency duties for small firms using chatbots or AI content | Small EU businesses | Lead only: news headlines, pages not opened | Unknown |
| 11 | Deforestation rule (EUDR) due-diligence statements for small importers | Small importers of wood, coffee, cocoa and similar | Lead only: the page fetched was a vendor home page | Unknown; vendors seen serve large firms |

Notes for the next run:
- Two Shopify community threads asking merchants what they would pay for held no merchant answers, only developers asking. "Idea list" blog posts mostly contain guessed prices. Do not count them as demand.
- The strongest signal so far is number 1: a dated legal obligation, a named survey with real respondents, and a stated request (templates). New rules with deadlines look like a better source of candidates than idea lists. Look for more: packaging rules, e-invoicing mandates by country, accessibility law for online shops, product safety rules for marketplace sellers.
- Sources opened: https://martel-innovate.com/?p=363037, https://dev.to/the_nortern_dev/the-i-would-pay-50month-to-never-do-this-again-list-3kfb, https://bigideasdb.com/small-business-software-pain-points-2026, https://community.shopify.com/t/what-is-the-100-month-problem-that-no-app-has-solved-yet/577348, https://community.shopify.com/t/what-shopify-apps-features-do-you-wish-existed/607819

### Added in the 18:00 UTC run (regulation-driven candidates)

| # | Candidate | Who has the problem | Signal | What a first look at rivals showed |
| --- | --- | --- | --- | --- |
| 12 | EU responsible person for non-EU sellers (product safety rule, GPSR) | Small UK and US sellers on Etsy, Shopify, eBay | Real: a merchant with 1 to 2 EU sales a month calls a 139 EUR yearly fee not worth it (Shopify community, Oct 2024); freelancers sell it from 100 to 200 USD; Euverify charges 490 GBP a year | **Fails hard filter 2.** The seller of this service becomes the legally named responsible person in the EU. That puts the owner's company and liability at the centre |
| 13 | GPSR paperwork kit only (risk file, label text, listing wording), no representative role | Same sellers | Same pain, but the thing they must buy is the EU address, which a kit does not give | Weak: solves the cheaper half of the problem |
| 14 | Packaging registration help across EU countries (Germany's LUCID and equivalents) | Small cross-border online sellers | Real obligation with fines; freelancers sell registration help; marketplaces block unregistered sellers | Unchecked. Licensing itself must be bought from approved schemes; a helper would be a guide plus reminders. Rivals not yet searched |
| 15 | Accessibility law (EAA) help for small online shops | EU online shops above the micro-business threshold | Real obligation since June 2025; many law-firm and vendor articles | Crowded: accessiBe, Level Access, Siteimprove, iubenda, Trusted Shops and Shopify apps all sell this. Same market as the dropped accessibility idea |
| 16 | E-invoicing mandate readiness by country | Small firms in Germany, France, Belgium, Poland, Spain | Real obligations with dates | Crowded: every invoicing vendor sells it as a feature |

Update on number 1 (Cyber Resilience Act kit): weaker than it looked. The EU-funded OCCTET project released a free open-source toolkit for small firms in September 2026, including a free guided self-assessment (Eclipse Foundation announcement). A paid tool, CRA-Ready, lists from 49 USD a month with no reviews yet. A free, EU-backed option that covers the core job is a drop reason under the gate unless customers can be shown to want something it lacks. Sources: https://newsroom.eclipse.org/node/44033, https://www.capterra.com/p/10045966/CRA-Ready/

Pattern so far: where a rule creates demand, either vendors and free official tools arrive quickly (1, 15, 16), or the thing customers must buy is a legal role, not software (12). The gaps left are small.

Sources opened this run: https://community.shopify.com/t/eu-ni-general-product-safety-regulations-gpsd-gpsr-total-nightmare/338849/11, https://euverify.com/resource/gpsr-compliance-for-etsy-listings/, https://www.printful.com/blog/germany-epr-registration

### Added in the 19:00 UTC run (places where customers speak, and Spanish-language niches)

Search results only this run; pages not opened, so these rows can drop an idea but not pass one.

| # | Candidate | Who has the problem | What the search showed |
| --- | --- | --- | --- |
| 17 | Guest registration with the Spanish police system (SES.Hospedajes) for holiday-let owners | Spanish holiday-let owners | Crowded: Chekin, Smoobu, Minut, Holidu all publish guides and sell it |
| 18 | Replying to Google reviews for local businesses | Local shops, clinics, trades | Crowded on both sides: agencies and freelancers from about 149 USD a month, and many software tools (ReviewInstant, Review Voice, Paige, GMB Helper AI, Cloutly) |
| 19 | Self-management tool for small Spanish owners' associations | Small buildings without an administrator | Crowded: Capterra Spain lists a whole category with free options; Fincfy, Comunix, Plusvecinos, ComunicAPP |
| 20 | Time-savers for Etsy sellers (bulk listing, renewals, reports) | Etsy sellers | Crowded: Crosslist, List Perfectly, Craftybase, BulkListingPro |
| 21 | "Simple version" of a heavy tool (CRM, accounting) for very small firms | Micro businesses | Crowded: Less Annoying CRM, OnePageCRM, SimpleCRM and many more |
| 22 | Operations reporting clean-up for agencies | Small agencies | Carried from the vendor blog in the first run; no customer voice found |

## Where the search stands

22 candidates, plus the 4 earlier runners-up. Result after hard filters and a first look at rivals:

- **Dropped or failing, 21:** every general-purpose idea found by searching already has several sellers, usually including a free one.
- **Still open, 3:** trademark watch (2), packaging registration help across EU countries (14), chasing clients for tax documents (3). None has strong evidence yet. They go through the full competitor gate next.

What this says about the method: a problem that is easy to find by searching is, for the same reason, already served. Collecting ideas from search results and idea lists will keep producing crowded markets. If the three open ideas fail the gate, the scout should stop collecting this way and report to the coordinator with these options for the owner:

1. **Narrow and specific beats new.** Pick a proven, paid category and serve one small group it serves badly (one trade, one country, one language), where rivals' own reviews show the complaint. This accepts rivals and needs evidence of the complaint, which the gate already asks for.
2. **Sell the finished job, not a tool.** Where people pay freelancers or agencies monthly for repeatable work, agents can deliver the same result for less. The rival is human labour, and the price gap is real. Fits the budget rule well because customers already pay.
3. **Start from a channel, not an idea.** Choose a place where buyers already gather and can be reached cheaply (a marketplace, an app store, a directory), then find what is missing there.

## Step 3: the three open ideas (20:00 UTC run)

All three fail. None reached a full gate file because each hit a drop rule early.

**Trademark watch: dropped.** Launch market considered: small EU brand owners.
- Free option that does the core job: the law firm Metzler Legal monitors the EUIPO register free, checks weekly and emails on identical or similar marks (https://metzler-legal.de/markenmonitoring_en.html).
- Paid rivals at or below any price we could charge: IP Defender from 6 USD a month per country (Slashdot listing, vendor data), Patentir 32 EUR a month, Trademark Dashboard 39 GBP a month for 5 alerts covering UK, EU, US, Japan and Australia, IT-Recht Kanzlei 29 EUR a month with a lawyer behind it (2019 article).
- Breadth: Slashdot lists 24 products in the category; Markify Watch covers 190+ jurisdictions; GleanMark has a free plan for 3 US marks.
- It also sits next to legal advice (hard filter 5): customers want to know whether to oppose, which we may not tell them.
- Sources: https://www.capterra.com/p/10047690/Trademark-Dashboard/, https://www.capterra.com/p/10048041/GleanMark/, https://www.capterra.com/p/10011229/Markify-Watch/, https://slashdot.org/software/trademark-monitoring/, https://www.it-recht-kanzlei.de/markenueberwachung-pakete.html

**Packaging registration help: dropped.** Search results only. Established services sell exactly this to small online sellers across EU countries (ecosistant self-service and premium, Lizenzero by Interzero, ERP Recycling), and Amazon runs its own packaging compliance service for its sellers.

**Tax document chasing: dropped.** Search results only. A full category exists: Content Snare, TaxDome, FileInvite, CollectCue, idutax, RequestFlow, ClientClose, FinishTax.

## Result of the second search

26 ideas looked at (4 earlier runners-up and 22 new). None passed. No shortlist goes to the owner from this search.

This is the gate working as intended, and it is also a verdict on the method: looking for an unserved software idea by searching the web finds served markets. The coordinator takes the three options recorded above to the owner, with a recommendation.
