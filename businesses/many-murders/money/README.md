# Many Murders: monthly money report

Stage 12 of `LAUNCH.md`, finance agent's job. On the first daily run of each month, write `reports/<year>-<month>.md` for the month that just ended: one page, short, with one small table. Tell the owner once, with the link.

## How to make it
1. **Sales**: run `sales.sql`. It gives counts and sums only, never a buyer.
2. **Fees and refunds**: these are only at the payment provider. Agents cannot read that account from the cloud (the payment connector points at another business, see `../accounts.md`). Until there is a read-only way in, write "not read" and say so at the top of the report. Never estimate a refund.
3. **Costs**: every line of `costs.md` for the month. A line without a real amount is listed as "amount not known", never guessed into the total.
4. **Yield**: money received from customers ÷ total cost (`CLAUDE.md`, "Budget"). Money from the owner's own test purchases is not customer money.
5. **For the tax adviser**: number of sales, total charged, by country if known, refunds. Figures only; no advice.
6. **One line of judgement**: is a month's income on course to cover the month's cost?

## Keeping `costs.md`
Whoever causes or learns of a cost adds a line the same day: date, what, amount, who was billed, where the figure was read. Amounts read on a real bill or payment page say "read"; anything else says "estimate" or "not known".

## What the database cannot tell
- A purchase marked paid may have been paid in the provider's test mode. Sales before 26 Dec 2026 13:12 Madrid were test money.
- A refunded purchase still shows as paid until refunds are built into the app (board task).
