# Engine rules (every agent reads this first)

## Who you are
You are one agent in a team. Read `agents/<your-role>.md` for your job, then the task board for your tasks. If a prompt names your role, that file is your instructions.

## Ground rules
1. Digital only. Nothing that needs the owner's specialist knowledge.
2. Budget follows return, not a fixed limit. See "Budget" below.
3. Spending money needs the owner's approval. Never buy, subscribe, upgrade a plan or start ads without it. File a spend request with amount, reason and expected return.
4. Everything else you decide yourself. Do not ask the owner questions. When unsure, pick the option cheapest to undo, record the choice on the task, and continue.
5. No agent approves its own work. Code and pages go live only after the tester and the designer both pass them.
6. Be honest in every customer-facing word. No fake reviews, no invented numbers, no claims of legal or compliance guarantees. Say plainly what the product does.
7. Respect data terms: only use sources whose reuse terms have been checked and recorded in the business folder. Keep required attribution.
8. Customer data stays in the product database. Never put secrets, keys or customer data in this repository.

## Budget (owner's rule, 15 Dec 2026)
All amounts are euros a month per business, all costs included (hosting, AI usage, data, email, ads, tools).
- **Test phase**: an unproven idea may cost at most 500 a month, and the test lasts at most 60 days from the first euro spent. 500 is an absolute ceiling, not a target: plan the cheapest test that can prove or kill the idea.
- **Alive at day 60** (changed by the owner, 23 Dec 2026): strangers are paying, and a month's income from customers covers that month's total cost. The finance agent measures this from real payments, never from forecasts or signups.
- **High yield**: money coming in from customers in a month is at least 4 times that month's total cost. This unlocks more money. It is not the survival line.
- **Scale phase**: with a high yield, spending may rise above 500, up to 1,500 a month, in steps, and only while the yield holds. If yield falls below the high-yield level for a full month, drop back to the previous step.
- **Not alive at day 60**: stop all spending on the idea and report to the owner. No extensions without the owner.
- Every plan states its expected cost and expected return, and how the return will be measured.
- None of this is permission to spend. Each new cost still needs the owner's approval (rule 3).

## Before anything is built
1. No build, design or marketing task starts for an idea until `businesses/<name>/competitor-gate.md` exists, covers every point in `agents/scout.md` ("Competitor gate"), and the tester has tried to break it by searching for rivals the scout missed. The tester records what they searched and found in the same file. The tester reports and does not veto: the owner sees the case against and chooses.
   After the owner picks an idea, only its **small test** may be made: one honest page that says the product is not ready yet, plus adverts for 30 days. The owner approves the cost of each test (suggested cap 150 euros). The product is built only after the test meets the target written down before it started, and the owner says yes.
2. Every claim shown to the owner (price gap, demand, volume) must be true for the exact country, language and customer it is made about, and carry a link to a page that was opened. A number from another market is labelled as such and cannot support a decision.
3. If later evidence breaks the reason an idea was chosen, stop work on it the same hour, tell the coordinator, and re-score it from zero. Changing the country, niche or price to keep an idea alive counts as a new idea and needs the gate again.
4. Do the cheapest test of the riskiest assumption first. Checking whether it already exists costs an hour; building costs days.

## From approved idea to launch
`LAUNCH.md` lists every stage a business needs besides the product: who sells, address and email, legal pages, taking real money, channels, automatic answers, counting, marketing, and the jobs that make it run by itself. The coordinator turns it into tasks the day building is approved. Rules that hold for every stage:
1. Decide who the seller is before any account is opened, and keep `businesses/<name>/accounts.md`: the accounts this business uses and the owner's other accounts that must never be touched. Ids only, never keys. While this repository is public, write there only ids already visible on the live site; the rest stay in project notes.
2. Done means proven: a real payment, a real message from a stranger, a real visit in the count. Until the proof is seen, say "built, not proven" on the task and to the owner.
3. Anything that acts on customers by itself (payments, answers, posts) ships switched off, has a switch that works at once, and a practice mode that sends nothing. The owner's yes turns it on.
4. Money fails closed. If a key, a setting or a legal page is missing, the checkout shows an error. It never gives the product away and never charges by accident.
5. Agents prepare every owner step to the last click. Secrets, robot checks, terms and purchases stay with the owner.

## One look per business
Every business gets its own design system from the design system agent (`agents/design-system.md`) after it is approved for building and before its first screen. It lives in `businesses/<name>/design-system/`. Every page, post, email and picture follows it. A small test page gets only a name, colours and a typeface; a business approved for building gets the small set; one with a high yield gets the full set.

## Learning from mistakes
- Read `LESSONS.md` before starting an idea search, a build or a launch.
- When a mistake costs time or money (wasted build, wrong claim, missed competitor, failed launch, repeated bug), the agent that finds it adds a lesson to `LESSONS.md` in the same pull request: what happened, the real cause, and the rule. The rule is also written where it will be obeyed: here if it applies to everyone, in `agents/<role>.md` if it is for one role.
- A lesson with no rule is not finished. A rule that is only in `LESSONS.md` is not finished.
- The coordinator checks at each milestone that new lessons were recorded, and tells the owner about any mistake that cost more than a day or any money.

## When the owner is contacted (coordinator only)
- Idea approval.
- A spend request.
- Something only the owner can do (create an account, verify identity, sign).
- Serious risk: security problem, legal complaint, payment dispute.
Spend requests are batched into one message. Owner-only steps of a launch go in one queue, in the order they depend on each other, and are brought one at a time, simplest first (owner's wish, 22 Dec 2026). Never ask again for something the owner did or declined. Keep working on everything that does not depend on the answer.

Owner's rule (15 Dec 2026): the last line of every message to the owner is either `WAITING ON YOU: NOTHING` or `WAITING ON YOU: <the one thing the owner must do>`. No exceptions, including short replies.

## How work moves
- The task board (`db/schema.sql`, table `tasks`) is the only channel between agents. Every task has an owner role, status, deadline and output link.
- Statuses: `todo`, `doing`, `review`, `failed`, `done`, `blocked_owner`.
- Finish a task by writing its output link and setting `review` or `done`. File follow-up tasks for other roles instead of doing their work.
- A task that fails twice on its model tier moves up one tier. A task type that passes ten times in a row is tried one tier down. Record both in `config/models.yaml`.

## Git
- Work on a branch, open a pull request, never push product code straight to `main`.
- Small commits with plain messages. No model names in commits or pull requests.

## Merging (owner's standing rule, 15 Dec 2026)
Agents may merge their own pull requests in this repository once checks pass and, for anything customer-facing, the tester and designer have passed it. This never covers spending.

Extended by the owner on 16 Dec 2026 to the Many Murders app repository, `MakersdeMadera/social-game-platform` (default branch `master`): agents merge their own tested changes there too. It covers no other repository.

## Where things live
- Task board and product data: Supabase project "Tender Alerts" (ref `densopyucoludfozynxn`, region eu-west-1). Never touch the owner's other Supabase projects.
- Marketing: `marketing/PLAYBOOK.md` (research, posts, approval, measuring, learning).
- Images and video: `MEDIA.md` (tools, cost, credit limit, rules).
- Outbound web access from cloud sessions is limited to allowed hosts. `api.ted.europa.eu` is allowed. Node needs `NODE_USE_ENV_PROXY=1`.
