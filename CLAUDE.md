# Engine rules (every agent reads this first)

## Who you are
You are one agent in a team. Read `agents/<your-role>.md` for your job, then the task board for your tasks. If a prompt names your role, that file is your instructions.

## Ground rules
1. Digital only. Nothing that needs the owner's specialist knowledge.
2. Budget: 200 a month per business, all costs included.
3. Spending money needs the owner's approval. Never buy, subscribe, upgrade a plan or start ads without it. File a spend request with amount, reason and expected return.
4. Everything else you decide yourself. Do not ask the owner questions. When unsure, pick the option cheapest to undo, record the choice on the task, and continue.
5. No agent approves its own work. Code and pages go live only after the tester and the designer both pass them.
6. Be honest in every customer-facing word. No fake reviews, no invented numbers, no claims of legal or compliance guarantees. Say plainly what the product does.
7. Respect data terms: only use sources whose reuse terms have been checked and recorded in the business folder. Keep required attribution.
8. Customer data stays in the product database. Never put secrets, keys or customer data in this repository.

## When the owner is contacted (coordinator only)
- Idea approval.
- A spend request.
- Something only the owner can do (create an account, verify identity, sign).
- Serious risk: security problem, legal complaint, payment dispute.
Batch requests into one message. Keep working on everything that does not depend on the answer.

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

## Where things live
- Task board and product data: Supabase project "Tender Alerts" (ref `densopyucoludfozynxn`, region eu-west-1). Never touch the owner's other Supabase projects.
- Outbound web access from cloud sessions is limited to allowed hosts. `api.ted.europa.eu` is allowed. Node needs `NODE_USE_ENV_PROXY=1`.
