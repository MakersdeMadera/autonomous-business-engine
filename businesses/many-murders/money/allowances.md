# Many Murders: allowances and prepaid credit

Stage 12 of `LAUNCH.md`, finance agent's job. On the first daily run of each week (Monday), run `allowances.sql`, fill in a new row below, and file a spend request before anything runs out. Tell the owner only when a line passes its warning mark.

| Allowance | Limit | Warn at | Can agents read it? |
|---|---|---|---|
| WhatsApp replies | 1,000 free a month per number; the assistant stops itself at 300 | 600 in a month | Assistant's answers: yes, `allowances.sql`. Messages the game sends guests during a night: not counted here yet |
| Emails | 3,000 a month and 100 a day, received ones count too | 2,000 in a month | Assistant's emails: yes. The sending service's own counter: no |
| AI credit for answers | 10 USD bought 26 Dec 2026, no automatic refill, expires after a year | When the site's log says the AI service refused (402 or 403) | Balance: no. Each answer costs a small part; count answers as a guide |
| Media credits | Limits in `MEDIA.md` | As `MEDIA.md` says | Yes, through the media connector |
| Domain | Renews 24 Dec 2027 | 30 days before | Date known |
| Owner's WhatsApp cost cap | 20 EUR a month approved | Any charge at all | No payment card is on the WhatsApp account, so no charge is possible yet |

## Readings
| Date | WhatsApp answered / arrived | Email | Instagram comments | Instagram messages | Note |
|---|---|---|---|---|---|
| 30 Dec 2026 | 1 / 2 | 1 / 2 | 2 / 4 | 2 / 3 | December so far. Far below every limit. First reading |

## Not covered yet
- The game's own WhatsApp messages to guests count towards the 1,000 but are not in this query. No full night has been played yet; add the count when one has.
- The AI credit balance and the email service's counter can only be read in the owner's browser.
