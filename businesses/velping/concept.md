# Velping: concept and status

## Status (owner's decision, 15 Dec 2026)
Velping runs **apart from the engine's normal rules**. The 60-day proof, the 4 times yield test and the "no two-sided businesses" filter do not apply to it. Spending still needs the owner's approval, and the engine's honesty, data and learning rules still apply. The idea was developed by the owner over several years; agents treat the owner's design as the starting point, not as something to re-score.

Nothing is built by agents until the owner approves a plan for it.

## The core idea, in the owner's words
- "Like Airbnb was to hotels and what Uber is to taxis. A way to reimagine volunteering."
- "The key to the concept is that we must give the volunteers the power": volunteers rank NGOs, and the app does volunteer management for the NGOs.
- "Key to this is the development of a sims type world where people build a city based on their volunteer contribution. This city continues to grow and thrive even if the user stops volunteering. This city is key to volunteer and user retention."

## How it pays for itself (owner, 15 Dec 2026)
1. NGOs pay for volunteer management, which is expensive and slow for them today. With wide adoption Velping becomes the source of volunteer data.
2. Volunteers say who they work for. Velping builds league tables of companies whose people really volunteer and sells that data to companies for their social responsibility reports. (The owner typed "car reports"; read as CSR reports, not confirmed.)
3. Companies pay to offer perks to volunteers, as a marketing cost.

All three depend on a large base of active volunteers, so volunteers come first, then NGOs, then companies.

## The problem to overcome: "The New Volunteer Workforce"
Eisner, Grimm, Maynard, Washburn, Stanford Social Innovation Review, Winter 2009. Read in full on 15 Dec 2026 at https://ssir.org/articles/entry/the_new_volunteer_workforce. All figures are for the United States, 2005 to 2007, and are not evidence about Spain or today.

Headline: of 61.2 million people who volunteered in 2006, 21.7 million (more than a third) gave no time to any cause the next year. That was about 1.9 billion hours, valued at about 38 billion US dollars. The drop-out share rose from 32% to 36% in one year. The authors say people do not lack time, they lack interesting opportunities, and that fewer than half of nonprofits that manage volunteers use a significant number of good volunteer management practices.

The paper names five reasons volunteers leave. Each is a failure by the organisation, not by the volunteer, which is the case for moving power to the volunteer.

| Reason in the paper | What the paper says | What Velping has (from the existing database structure) | Gap |
| --- | --- | --- | --- |
| Not matching volunteers' skills with assignments | Skilled people get manual work. Volunteers in professional or management roles returned at 74%, general labour at 53% | Volunteers choose their own projects | No skills on the profile and no skill needs on projects were seen. Matching by skill is missing |
| Failing to recognise volunteers' contributions | Donors are listed by amount, volunteers almost never by hours | The city: every verified hour becomes something visible and lasting | The city recognises the volunteer privately. Public recognition by the NGO is not covered |
| Not measuring the value of volunteers | Without a money value, leaders do not invest. One charity showed a return of more than 15 times on one volunteer organiser | Verified hours (QR, location, peer and NGO validation) and a ledger | No report to the NGO that turns hours into value. This report is also what revenue stream 1 sells |
| Failing to train and invest in volunteers and staff | A third of paid staff who manage volunteers had no training in it | Nothing seen | Onboarding and training content per project is missing |
| Failing to provide strong leadership | "90 percent of our labor is performed by volunteers, yet our strategic plan makes no mention of them" | Public NGO ratings (friendliness, reliability, organisation) make poor management visible | Ratings need a fair process for disputes, or NGOs will not join |

Other points from the paper that shape the design:
- The word "volunteer" itself signals "free" and "nice, but not necessary". The paper suggests real role titles. The city and profile can show roles, not just hours.
- "Creating bonding experiences": growing responsibility over time keeps people. The game's progression can mirror this (new roles unlock, not only new buildings).
- The paper's sources of new volunteers: retired people, young people, company staff doing skilled work, and religious groups. Revenue streams 2 and 3 depend on the company group.
- The paper is written for nonprofit leaders and asks them to change. Velping's bet is the opposite route: change the volunteer's side so NGOs have to follow.

## Owner's design answers to the gaps (15 Dec 2026)
- **Skills matching**: the volunteer profile lists passions and skills. A match happens when an NGO is looking for that profile. This "might even become a paid service for an NGO" (a possible fourth revenue stream, or part of stream 1).
- **Recognition**: NGOs can set automated thank-you messages and offer other rewards to volunteers.
- **Training**: eventually, a place in the city the player can enter to receive specific training that qualifies them for a specific volunteer post. "Perhaps not at the beginning though": a later phase, not the first version.

Still open after these answers: the report that shows an NGO what its volunteers' hours are worth, and a fair process for NGO rating disputes.

## NGO rating disputes: model borrowed from Uber and Airbnb (owner asked, 15 Dec 2026)
What the two do, from their own pages opened on 15 Dec 2026:
- **Uber** (https://www.uber.com/blog/ratings-protection, https://www.uber.com/gr/en/drive/basics/how-ratings-work/): the score is the average of the last 500 ratings. Ratings are anonymous and not tied to a trip. Uber removes two kinds of low rating by itself: those from riders whose ratings are "consistently low", and those whose feedback is about things beyond the driver's control (navigation, traffic, wrong pin, co-rider behaviour, app or price). A low rating "may ask" for a reason. Both sides rate each other. No way for a driver to dispute a single rating is described on these pages.
- **Airbnb** (https://www.airbnb.com/help/article/2673, https://www.airbnb.com/resources/hosting-homes/a/how-to-handle-a-retaliatory-review-552): a host can report a review with a reason and evidence, but only on fixed grounds: irrelevant, fake (no real reservation), pressure or reward for a review, competitor or affiliated reviewer, retaliation after the reviewer's own rule-breaking was reported, or abusive content. Airbnb "generally doesn't mediate disputes concerning review accuracy", and disagreeing with a star rating is not a ground. The host's remedy for that is a public response. Not confirmed on the pages read: the review time window and whether both reviews stay hidden until both are written.

The shared principle: neither platform judges who is telling the truth. They remove ratings on mechanical grounds and let volume and a public reply handle the rest. That suits Velping because it needs no human judge.

Proposed model for Velping (proposal, not yet approved by the owner):
1. Only a volunteer with a verified participation can rate that NGO, once per project.
2. The NGO's score is the average of its most recent ratings (a rolling window), so an NGO that improves can recover. No score is shown until a minimum number of ratings exists, which also protects the anonymity of volunteers at small NGOs.
3. Ratings are anonymous to the NGO and shown in aggregate.
4. A low rating asks for a reason from a short list. Reasons outside the NGO's control (weather, event cancelled by authorities, app problem) do not count toward the score.
5. Ratings from volunteers who rate everything low are excluded automatically.
6. The NGO can post one public reply to any written review.
7. The NGO can report a review only on fixed grounds: no verified attendance, not about the project, abusive content, conflict of interest, or retaliation after the NGO reported that volunteer's conduct. These are checked against records, not argued. "We disagree" is not a ground.
8. Trying to pressure or reward volunteers for ratings is itself a violation that can hide the NGO's score.

Owner's decision, 15 Dec 2026: **NGOs do not rate volunteers.** Ratings go one way. Reason: rating volunteers would be more work for NGOs and would bring back the volunteer management burden Velping is meant to remove.

Open: the window size and minimum count.

## Open design questions (for the owner, no hurry)
1. If the city keeps growing when the user stops volunteering, what does volunteering again add that waiting does not? The pull back needs to be clear without punishing absence.
2. Which city and which first NGOs.
3. How rating disputes from NGOs are handled without a person judging each one.
4. What consent volunteers give before their employer appears in a company league table.

## Not yet done
- A full competitor search (only three searches so far, see `first-look.md`).
- Any check of prices or demand for revenue streams 2 and 3.
- A review of the owner's earlier work on the idea; the agents have only seen the database structure. The "gap" column is based on a structure-only look on 15 Dec and may miss things the owner already designed.

## City mechanic, as the owner defined it (21 Dec 2026)
This replaces any earlier description of the city as something that grows from logged hours.
- **Currency.** Every 15 minutes of confirmed volunteering gives the volunteer one city token. The name is open; working name "Lumen" (reads the same in Spanish, English and Portuguese).
- **No hour logging.** Tokens arrive from the volunteer work itself. Opening the map shows the credit available to spend.
- **Restoring.** Every building starts dilapidated. One token lights one light, and each light restores that part of the building so it looks new. When a building is fully lit, the volunteer may pick the next building to restore.
- **Flourishing.** A fully lit building never fades and keeps flourishing over time: more visitors, gatherings on its rooftop or in its garden (depending on the building), more flowers and plants.
- **Loss.** A building that is not fully lit slowly loses light, about a couple of lights a month. This is the engine that keeps people volunteering.
- **Meaning.** Volunteering brings life back to the city; the impact lasts long after the work is finished; if people stop volunteering, the world suffers loss.
- **Languages.** Interface in Spanish, English and Portuguese.
- **Order of work.** The city is built before any advertising or launch. The owner is comparing two prototype cities made from one prompt before the build is planned.

Open points for the build plan: the currency name; how volunteer time is confirmed without work for the NGO (the token supply depends on it); whether lights can be lost from a building the volunteer has not chosen yet.
