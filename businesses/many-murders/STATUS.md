# Many Murders: status

**Owner's decision, 15 Dec 2026: run it apart from the engine's normal rules, like Velping.**

- It did not pass the competitor gate in English or Spanish (see `competitor-gate.md`). The owner chose to build it anyway as their own project, on the parts no rival has.
- The 60-day proof, the 4 times yield test and the competitor gate do not decide its fate. Spending still needs the owner's approval each time. Honesty, data, testing and design-review rules still apply.
- Languages: English and Spanish from the start, Spanish written natively.
- Nothing is built until the owner approves `build-plan.md`.

## Where it stands, 16 Dec 2026

- The owner pointed to the earlier build (repository `MakersdeMadera/social-game-platform`, working name "Nightshade") and chose to host it in the engine's database (schema `many_murders`). Agents may merge their own tested changes there.
- Published on Vercel and working on the new database: three games, English and Spanish. Still behind the owner's Vercel sign-in, so guests cannot open it yet.
- Merged in the app repository: casting and stand-in fixes (1), games loaded at build (2), calendar time fix (3), removed-guest message and confirmation (4), group-chat messages and safe group link (5), private WhatsApp messages (6).
- WhatsApp is the owner's chosen selling point. Design, prices and setup: `whatsapp.md`.

Waiting on the owner:
- WhatsApp: cost limit confirmed, a new number in the Made de Madera Meta account, six settings in Vercel, the webhook.
- Site reachable without Vercel sign-in (Deployment Protection set to Standard, or a custom domain).
- Stripe account for real payments. Checkout is still a test checkout.

Still to do by agents: rename from "Nightshade", link preview picture, designer review, native read of new Spanish texts, a full game on real phones once the number exists.

## Five new games, 24 Dec 2026

- The owner asked for more games, not only murders. Live in the app (pull request 35): The Siren's Share (pirates), Last Call at Perdition (Wild West), The Butler Posted It (billionaires, all invented), The Last Heartbeat (vampires), The Double Agent (1965 spies). Eight games in total, English and Spanish, 6 to 8 players, 18+ for the new ones.
- Checks: simulated nights with silent guests and lost clues, ten nights played in a browser, and one fresh reader per story with three clues missing. Each reader found the right answers.
- The readers found faults the simulations could not: two culprits obvious by act two, clues that contradicted each other, two billionaires too close to real people. All were fixed. A second round of fresh readers went through the changed stories (all solved them, but three culprits were still 84 to 95% certain by act two), and a third round read those three after the changes: 76, 57 and 52%. Corrections: pull request 36. Nobody has played a full night with real people.
- The host's character list showed a difficulty and a "good for the host" mark that could single out the culprit. In the five new stories innocent characters now carry the same marks. The three older stories still have this.
- For every new story: give it to a fresh reader with **all** clues of each act as well as with clues missing. Missing clues show whether it can be solved; all clues show whether it is solved too soon. The rule is in `agents/tester.md`.
