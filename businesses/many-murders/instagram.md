# Instagram replies

Comments and direct messages to instagram.com/manymurders are answered automatically since 26 Dec 2026. The code is in the app repository, `src/lib/instagram/`.

- **How it runs.** The site looks for new comments and messages every two minutes. Claude writes the answer from the shop's own texts. Fixed rules in the code hold back wrong prices, discounts, refund promises and other websites.
- **It answers alone:** price, players, ages, languages, how it works, refund rules, friendly comments. Every answer says it is automatic.
- **It passes to the owner:** payment problems, refund requests, complaints, allergies, collaborations, data requests, anything not in the facts. A scheduled check tells the owner five times a day.
- **Switch.** Setting `instagram_replies` in the app database: `on`, `draft` (writes, sends nothing), anything else is off. It works at once.
- **Practice.** A row with an id that starts with `test:` and status `retry` gets a draft answer that is never sent. Try difficult messages this way after every change to the rules.
- **Cost.** Prepaid AI credit, $10 bought by the owner on 26 Dec 2026, at most about $0.0025 an answer (estimate). It does not refill itself: when it runs out nothing is answered, and the logs say "no decision".
- **Not proven yet.** Messages from people with no link to the business. Tested so far only from the owner's other account.
