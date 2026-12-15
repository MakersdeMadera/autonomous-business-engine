# Many Murders: first-version build plan (draft for the owner's approval)

Based on the owner's design notes (`design-notes.md`). Status and rules: `STATUS.md`.

## What already exists (found 15 Dec 2026)
The owner's earlier work is the repository `MakersdeMadera/social-game-platform` (working name "Nightshade"), last changed 31 Aug 2026, deployed on Vercel as project `social-game-platform`. Read from its README, `docs/CONTEXT.md` and file list; the code has not been run or tested by the agents yet.

Built, according to its own notes:
- A game engine where "games are data, not code": characters, phases, information with a dependency graph, triggers, player actions, accusations, scoring, and redistribution of clues when a guest drops out.
- Three games as data, each about 1,400 lines, in English and Spanish: *Death at Blackwood Manor* (murder mystery, 6 to 8 players with two optional characters), *Omerta* (hidden traitor) and *The Midnight Count* (heist).
- The whole guest flow: shop page, game page, create the event, host dashboard with WhatsApp invitations, join link with no account, character choice, calendar file with reminders, the player's screen for preparation, live play, accusation, reveal and results, and sharing results.
- The host plays and is kept blind to the solution.
- Its own design system and a language switch.

Not built, according to its own notes:
- Real payment (checkout is a mock; Stripe is meant to go behind it).
- Reliable live updates on Vercel (it falls back to polling; its notes say to move to Supabase Realtime).
- Timed reminders by message, guest accounts and play history.
- No automated tests were seen in the file list.

Where it runs:
- Its database is a Supabase project in a separate organisation called "Nightshade", which the agents cannot see. Whether it is still running or paused is unknown.
- The Vercel deployment is in state "ready" but sits behind Vercel sign-in, so the public cannot open it.

**Consequence: the first version is mostly a matter of testing, finishing and launching this code, not building from zero.** The sections below describe the target; the order of work changes to:
1. Get the existing app running against a database the agents can reach (owner's choice below), and run all three games end to end.
2. Add automated tests for the engine and simulate each game many times at every player count, with drop-outs.
3. Tester and designer review of every screen in both languages; fix what they find.
4. Replace polling with proper live updates.
5. Real payment.
6. Real playtests, then launch.

Owner's choice needed for step 1: give the agents access to the "Nightshade" Supabase organisation, or let them load the app's tables into the engine's existing Supabase project (no new cost; the old data is only seed content).

## What the first version must prove
The owner's own test from the design notes: a group of strangers can buy, invite, prepare, play and enjoy the evening with nobody explaining anything, and afterwards say they would pay to host another one.

## What is in the first version
One story, written for 6 players with 2 optional extra characters (so 6, 7 or 8 can play), in English and in Spanish.

1. **Buy**: one page that sells the story, card payment, buy for yourself or as a gift.
2. **Create the evening**: date, time, place.
3. **Invite**: a link to share on WhatsApp. Guests accept or decline with no account and no app. Target: under a minute from invitation to confirmed character.
4. **Prepare**: add to calendar, reminder a week before and the day before, choose a character or let the host assign, character page (who you are, what everyone knows, what nobody knows, your objective), costume picture made of ordinary clothes.
5. **Host's planner**: who has accepted, who plays whom, a themed menu, and "who brings what".
6. **The night**: an audio introduction, then acts. Each guest gets short private prompts on their own phone. The group moves to the next act when ready. The host plays and does not know the answer. If a needed clue has not come out, the app nudges the player who holds it.
7. **A guest drops out**: the host removes them and the app hands their essential clues to others.
8. **Accusation, reveal and results**: everyone accuses in private, a reveal plays, then results with light-hearted awards and an invitation to host the next one.

The story is stored as data (characters, secrets, objectives, acts, prompts, dependencies between clues), separate from the app, so later stories and other game types such as the spy game need no new app.

## What is left out of the first version
A catalogue of many stories, the spy game and other types, the in-character AI helper, video, physical packs, licences for companies and venues, a native app, guest accounts and play history. All are in the design notes for later.

## Order of work
1. Story format and game engine, with automated tests.
2. Story one, in both languages. Agents play it through in simulation many times (every player count, with drop-outs) to find broken clue chains before any person sees it.
3. Invitation and preparation flow.
4. The night itself.
5. Payment.
6. Tester and designer pass on every screen, on real phone sizes.
7. Real playtests: the owner hosts once, then five groups play with no help.

## How success is measured
- Share of groups that finish the evening without asking for help.
- Answer to "would you pay 25 to 30 EUR to host another?". The design notes set the bar: 40 to 50 percent yes is strong; around 5 percent means stop.
- How many guests go on to host.

## What it needs from the owner
1. The database choice described under "What already exists".
2. A Stripe account, when step 5 is reached.
3. A domain name and its purchase, before public launch. Not needed to start building.
4. One evening to host the first playtest.

## Costs (estimates, not checked against current price lists)
- Database: the engine's existing Supabase project can hold it, so no new cost.
- Hosting on Vercel: possibly free to start; a paid plan may be required for commercial use. To be confirmed before launch and requested as spending if so.
- Domain: a normal .com is roughly 10 to 15 EUR a year.
- Pictures and audio: the owner's existing Higgsfield and ChatGPT accounts.
- Payment fees: a percentage of each sale, taken by Stripe.
No spending happens without a request and the owner's approval.

## Main risks
- Free and cheap rivals already cover the basic phone-run game. The first version has to win on the invitation and planning flow and on the quality of the story, especially in Spanish.
- Whether people enjoy phones at the dinner table is untested. The playtests answer this.
- One weak story spoils the evening for a whole group. Simulation plus the first real playtests are the guard.
