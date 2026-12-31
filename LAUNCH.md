# Launch kit: from an approved idea to a business that runs itself

Every business goes through these stages. They were learnt on Many Murders (15 to 26 Dec 2026), where most of them were discovered one at a time instead of planned. The coordinator turns this file into tasks on the board the day an idea is approved for building. Where Many Murders stands on each line: `businesses/many-murders/launch-status.md`.

Each step names the role that does it, the part only the owner can do, and the proof. **A step is done when its proof has been seen, not when the code is merged.**

Working code to copy is in the app repository `MakersdeMadera/social-game-platform` (paths in the last column). Copy it, do not rewrite it.

## The order, in one picture

```
1 Who sells ─► 2 Home ─► 3 Product ─► 4 Look
                 │
                 ▼
            5 Address ─► 6 Legal pages ─► 7 Money ──────────┐
                 │              │                            │
                 │              ▼                            ▼
                 └────► 8 Channels ─► 9 Answers        10 Counting ─► 11 Marketing ─► (adverts)
                                                                            │
                                                                            ▼
                                                                  12 Runs by itself
```

What turned out to depend on what:
- **Who sells** decides whose accounts everything else is opened in. Decide it first.
- **Legal pages** need the seller's name and a contact address, so they come after the address and its email.
- **A messaging channel** run through Meta needs a public privacy page and a data deletion page before Meta delivers real messages.
- **Real payments** need: terms, refund and help pages, the seller's details shown on them, receipts switched on, a checkout that closes when anything is missing, and only then the live key.
- **Automatic answers** need the channel connected, a paid AI credit (a spend request), one list of facts, and practice rounds.
- **Automatic posting** needs a business account on the channel, a sign-in that grants publishing and reading results, the owner's yes to the exact posts, and a switch.
- **Adverts** need counting in place, a test sale seen arriving in the advert platform, and the owner's yes to an amount.

## The stages

### 1. Who sells (coordinator, with the owner)
| Step | Owner only | Proof |
|---|---|---|
| Ask once: who is the seller, a person or which company? Record it in `businesses/<name>/accounts.md` | The decision | Written down before any account is opened |
| List in `accounts.md` every account the business uses and, next to it, the owner's other accounts that must never be touched. Ids only, never keys. While the repository is public, only ids already visible on the live site; the rest in project notes | | File exists; every agent reads it before using a connector or the owner's browser |
| Ask which email address the business's accounts are opened with | The address | Written in project memory, not in the repository |

Many Murders is run by the owner personally, but its domain was bought in a company account and its AI credit landed on a company bill, because this was not decided first.

### 2. Home (builder)
| Step | Owner only | Proof | Copy from |
|---|---|---|---|
| Repository, hosting project, own database schema | Create the repository and give access | A preview opens | |
| Previews never write to live data | | Build script read before the first push | `scripts/seed-on-build.mjs` |
| The public address answers without any sign-in | | Opened from a machine that is not signed in. A connector's settings page is not proof | |
| A heartbeat address that says the site and database are alive | | Called once | |
| List of settings the owner must paste (keys never pass through an agent) | Paste them, then say so | The feature answers; a redeploy after every saved setting | |

### 3. Product (builder, tester, designer)
| Step | Proof |
|---|---|
| Build the smallest version from the plan | Tests, type check and build pass |
| Tester plays the whole customer journey in a browser at phone size, in every launch language | Test report in the business folder |
| Anything a simulation cannot judge (a story, a guide, advice) goes to a fresh reader who has not seen the answer | Reader's report; a changed text gets a new reader |
| Each language is written on its own, never translated word for word | Native read of every new text |
| A page where the owner can edit the site's texts without a developer | Owner's edits applied once |
| One real use with real people before paid marketing | Date agreed with the owner |

### 4. Look (design system agent, designer)
Design system before the first screen (`agents/design-system.md`), pictures and video by `MEDIA.md`, and a link picture and title for every page that will be shared (`src/app/og`, `opengraph-image.tsx`). Proof: the designer's pass, and a shared link looked at in the real chat or social app.

### 5. Address (builder; finance for the spend)
| Step | Owner only | Proof |
|---|---|---|
| Spend request for the domain, with the renewal price | Buy it, in the seller's own account (stage 1) | Registered owner checked |
| Point the domain at the site; `www` redirects | Sometimes the DNS login | The site opens on the domain; link previews use it |
| The first address keeps working, with no redirect, if anything already points to it (webhooks, links already sent, policy links given to a platform) | | Old links opened after the change |
| A business email (`hello@`) that forwards to the owner. Free forwarding by DNS is enough to start | | A test email arrives |
| Later, switch every public contact to it: site, receipts, social profiles | | Each one looked at |

### 6. Legal pages (builder writes, tester checks, owner approves)
| Page | Notes | Copy from |
|---|---|---|
| Privacy | Must match what the database really stores. Changes when a tag or pixel is added | `src/lib/legal.ts` |
| Data deletion | A way to ask, even if by email | same |
| Terms, refunds, help | The refund rule is the owner's decision; say what you chose and ask | `src/lib/terms.ts` |
| Seller details at the foot | Name, contact email, tax number, address, phone, each from a setting | same |
| Cookie question | Only once something beyond our own counting is added | `src/lib/tags.ts` |
| Consent at checkout | Ticks for the terms and, for digital goods opened at once, the loss of the 14-day right | `src/app/checkout` |

Rules:
- These pages are written by agents, not lawyers. Say so to the owner, and give the owner one list of questions for their tax adviser before real sales. Never claim the pages make the business compliant (rule 6 in `CLAUDE.md`).
- Read the law at its source where reachable; if only a second-hand source could be read, say so on the task.
- Once a real sale exists, never overwrite the terms. Keep the old version for earlier buyers.
- The buyer gets a copy of what they agreed to, linked from the receipt.

### 7. Money (builder, finance, tester)
In this order. Each line waits for the one before.

| # | Step | Owner only | Proof | Copy from |
|---|---|---|---|---|
| 1 | Test account at the payment provider, separate from every other business of the owner | Claim it | Its id is in `accounts.md` | |
| 2 | Checkout in test mode | Paste the test key | Owner pays with a test card and lands on what they bought | `src/lib/stripe.ts` |
| 3 | A buyer who pays and closes the tab still gets the product | | Tried | `src/app/checkout/return` |
| 4 | **Checkout fails closed**: a missing, refused or live key without permission shows an error. It never gives the product away and never takes money by accident | | Tried with no key, a bad key and a live key without the flag | same |
| 5 | Stage 6 pages live, seller details set | Paste the details | Checkout opens only when all are present | |
| 6 | Receipts and refund emails on, with the business's name, colours and contact address | Say yes | A receipt read in a real inbox | |
| 7 | Live account | Identity, tax and bank details. Agents never store the tax number | Provider shows payments and payouts active | |
| 8 | Live key and the "allow live" setting | Paste the key; say "go live" | Checkout shows the provider's real page | |
| 9 | First real purchase | Buy one with their own card | Recorded as paid; receipt arrived with every link | |
| 10 | Refund it | Yes to the amount | Refund seen at the provider | |

Still to build for every business (see stage 12): refunds that do not need hand work, and a product that locks when refunded.

### 8. Channels (builder, marketer)
Open only the channels the plan needs. For each one:
| Step | Owner only | Proof |
|---|---|---|
| The account is created for the business itself, with its own password, as a business account | Create it, robot checks, terms, codes sent to their phone or email | The owner can sign in to it alone |
| Connect through the platform's official route with a separate machine user that can reach only this business | Generate the token and paste it | A message in and a reply out, both real |
| Ask at the first sign-in for every permission the plan will need (answering, publishing, reading results) | One sign-in | Permissions read back from the token |
| Profile filled in from the design system: picture, bio, link, contact | Anything the platform allows only from a phone | Profile looked at |
| Record the free limits and what happens after them | | In `businesses/<name>/` with a link |

Rules:
- Agents prepare every form to the last click. The owner does the robot check, the terms and the secrets.
- A sign-in that a platform refuses is tried once more at most. Then stop: a locked account costs more than a day's delay. Sign-ins from a place the owner does not usually use (travel) are refused more often.
- An agent's browser tools cannot choose files on the owner's computer. If a channel needs uploads by hand, make a phone page with the pictures, captions and ticks.
- Email sending for the business address needs its own sending account and DNS records.

### 9. Answers (support, builder)
Customers are answered automatically on every open channel.
| Part | Rule | Copy from |
|---|---|---|
| One list of facts | Price, who it is for, how it works, refund rule. Every channel reads the same list. A new owner rule is added there the same day | `src/lib/instagram/rules.ts` |
| A switch per channel | `on`, `draft` (writes, sends nothing), anything else off. Works at once, no redeploy. Ships off | `AppSetting` rows |
| Practice | Hard questions answered in draft and read by an agent before the owner is asked to switch on. Never practise while the switch is on | `src/lib/inbox/`, `src/lib/instagram/` |
| What it may answer alone | Facts from the list | |
| What it passes to the owner | Payments, refund requests, complaints, allergies and safety, collaborations, data requests, anything unknown | |
| How the owner hears | One short notice per case it could not answer. Nothing about answered messages (owner's rule, 26 Dec 2026) | `src/lib/inbox/` |
| Limits | A monthly cap inside the channel's free allowance; silence where an answer would intrude | |
| Honesty | Every automatic answer says it is automatic | |

Proof: one real question from the owner answered, then one from a person who is not connected to the accounts.

### 10. Counting (builder, finance)
| Step | Owner only | Proof | Copy from |
|---|---|---|---|
| Our own count without cookies: visits, where from, and the source saved on each sale | | A test visit and a test sale seen in the table | `src/lib/traffic.ts`, `src/app/api/hit` |
| Agents' own test rows carry a mark and are left out of every report | | | |
| Analytics, in a new account for this business | Accept the terms | A real visit seen arriving | `src/lib/tags.ts` |
| Advert pixels, in new accounts for this business | Accept the terms | A test sale seen arriving, before any advert | same |
| Turn off the platform's automatic extras (automatic events, matching, page details) | | Settings read back | |
| Cookie question and privacy page name exactly what is switched on | | Read in every language | |

Judge adverts by our own count. The platforms see only visitors who accept cookies.

### 11. Marketing (marketer)
Follow `marketing/PLAYBOOK.md`. It needs stages 4, 8 and 10 first. No advert without the owner's yes to an amount. Prepare the ad account, its billing details and the page connection while the film or post is still being made ("Before promoting a post" in the playbook), and give every campaign a card and a review date.

Being found by Google and AI assistants starts earlier, on the day stage 5 is done: `marketing/SEARCH.md`.

### 12. Runs by itself (coordinator, tester, finance, support)
The business is "running by itself" only when all of these are scheduled and have each run once with a real result. **None of these existed for Many Murders on 26 Dec 2026**; build them there first, then record the working version here.

| Job | Role | How often | Tells the owner |
|---|---|---|---|
| Fault check: buy with a test card, open what was bought, send a test message on each channel, look for errors and unanswered messages. A first, read-only version runs for Many Murders since 28 Dec 2026 (`businesses/many-murders/fault-check/`): pages answer, nothing is stuck. Copy it; buying and sending are still to build | tester | Daily | Only a fault it could not fix |
| Refunds inside the policy, made without hand work, and the product locked afterwards | support, finance | When asked | A refund outside the policy |
| Money report: sales, fees, refunds, every cost, yield, tax figures for the adviser | finance | Monthly | One page |
| Next month's posts and the lessons from last month | marketer | Monthly | One approval page |
| Selling review: where visitors stop, one change, and whether earlier changes helped (`agents/seller.md`) | seller | Weekly | One change and one number, or nothing |
| Campaign review: result against what we expected, and every lesson filed (`marketing/PLAYBOOK.md`, section 8) | marketer | Seven days after each campaign's last paid day | The result in three lines |
| Limits: free message allowances, AI credit, media credits, domain renewal | finance | Weekly | Before one runs out, with a spend request |
| Role agents scheduled in the cloud, each working its own tasks | coordinator | | |

## What only the owner can do
Seen so far. Plan them on day one and queue them in dependency order.
- Decide who the seller is; give identity, tax and bank details; talk to the tax adviser.
- Buy anything: domain, AI credit, media credits, adverts.
- Create accounts and accept terms: repository, payment provider, messaging app, social accounts, email sending, analytics, pixels.
- Pass robot checks; receive codes by phone or email; sign in from their own phone.
- Paste keys and secrets into the hosting settings.
- Say "go live", make the first real purchase, approve its refund.
- Approve the look, the legal texts, the refund rule, each month's posts.
- Gather real people for a first real use.

How to ask (owner's wishes, 22 Dec 2026): one thing at a time, simplest first, and an agent drives the browser up to the last click instead of sending instructions. Never ask for something the owner already did or declined.

## What it cost Many Murders (Dec 2026, one business, not a forecast)
- Domain: 20.99 EUR a year plus VAT at renewal.
- Payment provider: 0.70 EUR on a 29.99 EUR sale.
- AI answers: 10 USD of credit, the smallest amount sold.
- Messaging: 1,000 free replies a month per number, then charged per message.
- Email: forwarding free; sending free up to 3,000 a month.
- Pictures and video: about 0.06 EUR a credit; 2 credits a picture, 12.5 or more for 5 seconds of video.
- Database: shared with the engine's task board.
