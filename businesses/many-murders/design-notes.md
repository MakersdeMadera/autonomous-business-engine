# Many Murders: the owner's design notes

Source: the owner's own design conversation with an AI assistant, shared on 15 Dec 2026 (about 11,000 words). Market figures in that conversation were not fact-checked and its source links were lost in export, so none of its numbers are used as evidence here. The design ideas are the owner's and are the starting point for any build.

Owner's decision, 15 Dec 2026: English and Spanish from the start.

## The concept
- A fully phone-based murder mystery dinner. "The phone runs the game, but the game happens in the room." Success is measured by what happens away from the screen: a guest looks at the phone for 10 to 30 seconds, then goes back to talking.
- The host plays too and does not know who did it.
- Low script: each guest gets facts, secrets, objectives, things to find out and things to hide. "The facts are fixed. The dialogue is not."
- The evening runs in acts (arrival, act 1, dinner and act 2, act 3, accusation, reveal). The app moves the story on when the group is ready.
- Private prompts go to single players during the game. Key clues are planned, never random, and the app nudges a player if a needed clue has not come out.

## Before the night
- Buy for yourself or as a gift for someone else to host.
- Invite through WhatsApp with a link. No app install and no account needed to accept. Target: from invitation to confirmed character in under a minute.
- Guests accept, add it to their calendar, get a reminder a week before, and pick a character or let the host assign one.
- Character page: who you are, what everyone knows, what nobody knows, your objective, and a costume picture made of clothes people can really find.
- Host's planner: who has accepted, themed menu and recipes, and asking guests to bring things (wine, dessert).

## Selling
- One story sold in versions by number of players; adding players costs a small extra.
- Two kinds of purchase: "play tonight" (no preparation) and "plan an experience".
- Each party brings in several new people; after the reveal, guests are invited to host the next one.
- A profile of cases played, to encourage collecting.
- Prices discussed: about 25 to 40 EUR a game, 5 to 10 EUR for more players.

## Later ideas
- Other game types on the same system: the spy (one hidden double agent, every player has a mission, the spy can send false information, the spy can differ each time so a group can replay), heist, traitor, inheritance.
- A private in-character helper that answers only what that character may know at that point.
- Optional physical packs for premium games.
- Licences for companies, restaurants and hotels.

## How this fits the engine
Fits as designed:
- Web app opened from a link, no native app.
- One story as the first test, used to prove the system; stories sit on top of a reusable engine.
- The conversation's own advice matches the engine's rule of cheapest test first: one very good 8-player game, five groups playing without help, and the question "would you pay to host another?".

Needs a decision or a change:
- **Human-checked plots.** The conversation says plots and solutions should be reviewed and playtested by people. The engine allows under 20 minutes a week of human time. Proposal: agents write and test stories with simulated play-throughs, and real groups playtest only the first story.
- **Physical packs** are not digital-only. Leave out.
- **Company and venue licences** need selling by people. Leave out for now.
- **The app listening to the room** raises privacy problems. Leave out.
- **Spanish** must be written for Spanish speakers, not translated word for word (the conversation says the same).

## What rivals already do, and what they do not
See the tester's challenge in `competitor-gate.md`. Already common in English: a link per guest, no printing, private clues on the phone, rounds, accusation, reveal, host plays. Not found in any rival: the WhatsApp and calendar invitation flow, the party planner, repair when a guest drops out, the "host the next one" loop, and Spanish.
