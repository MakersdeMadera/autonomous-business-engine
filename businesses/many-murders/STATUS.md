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
