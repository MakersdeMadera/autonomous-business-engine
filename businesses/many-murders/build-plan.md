# Many Murders: first-version build plan (draft for the owner's approval)

Based on the owner's design notes (`design-notes.md`). Status and rules: `STATUS.md`.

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
1. Where the earlier Many Murders work is (repository or database), so it is reused and not rebuilt.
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
