# Tender alerts: build plan

Approved by the owner on 2026-12-15 as the engine's first business.

## Launch niche
- Trade: cleaning and facility services (CPV 9091*), with grounds maintenance (CPV 7731*) as the second trade.
- Country: Spain, in Spanish.
- The niche is a setting (CPV prefixes, country, language), not code. Changing or adding a niche must need no rebuild.

## Why this niche (TED search API, competition notices published 1 Nov to 15 Dec 2026)
| Trade | EU total | Spain | Germany | France |
| --- | --- | --- | --- | --- |
| Cleaning (9091) | 1,317 | 157 | 321 | 231 |
| Grounds maintenance (7731) | 795 | 76 | 88 | 157 |
| Consulting (7941) | 514 | 47 | 74 | 71 |
| Security (7971) | 492 | 26 | 140 | 75 |
| Training (805) | 453 | 23 | 20 | 70 |
| Advertising (7934) | 369 | 52 | 22 | 57 |

Cleaning has the most notices of any small-firm trade checked, about 30 a day across the EU and 3 to 4 a day in Spain. Spain also publishes smaller contracts on its national platform, which can be added as a second source.

## Data sources
1. TED search API, POST https://api.ted.europa.eu/v3/notices/search. No sign-in. Tested from the cloud on 2026-12-15. Covers larger contracts only (above EU thresholds).
2. Spain's Plataforma de Contratación del Sector Público open data. Described as public information available for reuse. Format and reuse terms NOT yet verified: read the syndication specification and the legal notice before using it.
3. UK Find a Tender, under the Open Government Licence. For a later English-language launch.

## Open checks before launch (first tasks)
- Read TED's legal notice and confirm commercial reuse and the attribution wording.
- Verify the Spanish platform's format and reuse terms.
- Check Spanish competitors and their prices. Not done yet.
- TED returned empty replies on 3 of about 75 rapid requests. Add retries and keep under one request a second.

## Product (version 1)
- Public pages: one per trade and region, listing open tenders with a plain summary. Indexed by search engines.
- Free weekly digest by email. Paid daily alerts with full summaries: what is wanted, value, deadline, how to bid, link to the official notice.
- Every page and email states that notices are free on official portals and that the service sells filtering and summaries.
- Stack: Vercel (site), Supabase (database, task board), Resend (email), Stripe (subscriptions).

## Build order
1. Designer: brand, design system, page layouts, email layout.
2. Builder: ingestion job (daily fetch, de-duplicate, store), then summaries, then public pages, then signup and digest, then Stripe.
3. Tester and designer: review each piece on the preview site. Nothing ships without both passing.
4. Coordinator: release, then switch on marketer, support and finance.

## Needs the owner
- An empty private GitHub repository named autonomous-business-engine (blocks the build).
- Approval for a domain (spend).
- A Stripe account (before paid plans go live).

## 30-day test
Fewer than 50 free digest signups and no paying customer in 30 days: switch trade once, then drop the idea.
