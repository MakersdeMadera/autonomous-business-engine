# Many Murders: first test of the existing app (15 Dec 2026)

App: repository `MakersdeMadera/social-game-platform` at commit `590e93b` (31 Aug 2026). Run in a cloud session against a local test database. Owner chose to host it in the engine's Supabase project.

## What was run and the result
| Check | Result |
| --- | --- |
| Install, create tables, load the three games | Passed |
| Type check | Passed |
| Production build | Passed |
| Lint | 2 errors, 1 warning (a React effect rule in the reveal screen) |
| Home, three game pages and checkout page in English and Spanish | All returned 200 |
| Every text in the three games present in both languages | Passed |
| Internal references in the game data (characters, clues, phases, actions, answers) | Passed |
| Simulated play of each game at 6, 7 and 8 players, and with each core character dropping out in act 1 or act 2 (`tests/simulate-games.ts`) | No crashes; three problems below |

Not yet done at the time of the simulation: a play-through in a real browser on phone sizes (first one now done, see "Browser play-through" below), the designer's review, and any test with real people.

## Problems found by the simulation
1. **Clues held by the two optional characters are lost when they are not played.** In all three games the optional characters hold clues marked as critical (Blackwood: `finch-warning`, `poppy-chemist`; Omerta: `franca-message`, `joey-diner`, `franca-deadline`; Midnight Count: `eddie-timing`, `bunny-corridor`). With 6 players none of them reaches anyone; with 7, one character's clues are lost. The engine marks them as delivered, and the app silently drops deliveries for characters nobody plays. Whether each mystery can still be solved without them has to be checked story by story.
2. **When a guest drops out, their clues for later acts are handed to another player at once**, not when that act opens. Example: Blackwood, a drop-out in act 1 hands over `vivienne-handwriting`, which belongs to act 3.
3. **Nothing special happens if the culprit drops out.** Their clues move, but the story then has no guilty player in the room.

## Browser play-through (added 23:55 UTC)
One full night played by a script in a phone-sized browser (iPhone 13 size), in Spanish: Death at Blackwood Manor with the 6 core characters, one host and 5 guests, on the local copy of the app.

What worked: game page, test checkout, planning, host dashboard, adding 5 guests, accepting the invitation, choosing a character (the host is not offered the culprit, so the host can play blind), calendar and contribution screen, private briefing, start, acts I to III with sealed notes, accusation by all 6, reveal, and results with awards and the "host the next one" prompt. The event ended in the state `completed`. No page errors in the browser and no sideways scrolling. The act and results screens look finished (dark theme, parchment notes).

Problems found:
4. **Server error on the host dashboard.** Whenever the dashboard shows guests with invitation links, the server logs `ReferenceError: window is not defined` and one request returns an error (HTTP 500). Cause: `src/components/invite-share.tsx` builds the WhatsApp link from `window.location.origin` while the page is still being built on the server. The page recovered in the test, but this has to be fixed before real use.
5. **English label in the Spanish screens.** The sealed note is headed "NOTE · ROMPE EL SELLO".
6. **Host shown as "sin confirmar"** (unconfirmed) in their own guest list until they choose a character.
7. **The name a guest types replaces the name the host entered** for them, without telling the host.
8. **A disabled "Guarda tu historial de casos · soon" button** on the results screen: an unfinished feature shown to players, with an English word.

## Second browser play-through (added 16 Dec, 01:00 UTC)
Same game in English, 6 players, but this time two guests chose the optional characters (Father Finch and Miss Poppy), so two core characters, including the killer Dr Helena, were left unplayed.

What worked: the whole night completes in English too, no page errors, no sideways scrolling. The host dashboard server error (problem 4) appeared again.

9. **The game can start without the killer, and then nobody can win. This is the most serious problem found so far.** The app lets guests pick optional characters while core characters are still free, and the host can press "Begin experience" as soon as everyone has any character. In the test the killer was not at the table, the accusation screen listed only the characters being played, so the right answer could not be chosen, and the results said "0/6 of you named the killer". A paying group would get an unsolvable mystery. Fix: offer optional characters only once all core characters are taken (or have the app assign characters), and refuse to start while a core character is free.

## Third round of browser play-throughs (added 16 Dec, 02:00 UTC)
Three more full nights on phone size, each guest taking the first character offered:

| Game | Language | Players | Result |
|---|---|---|---|
| Death at Blackwood Manor | Spanish | 8 (all characters) | Completed, 8 accusations sealed |
| Omerta | English | 6 | Completed, 6 accusations sealed |
| The Midnight Count | Spanish | 7 | Completed, 7 accusations sealed |

No page errors and no sideways scrolling in any of them. In every game the host is not offered the guilty character, so the host can play blind. The host dashboard server error (problem 4) appeared in every run. No new problems; problems 1 to 9 stand.

Still not tested: the party page, the calendar file, what guests see when the story text is read closely (a human or designer read of all three scripts), the designer's full review, and real people.

## Database
Tables created in the engine's Supabase project in a separate schema `many_murders` (not reachable through the public API). No game data loaded yet: the seed script needs a direct database connection, which the cloud session does not have.

## Next
Tasks 27 to 33 on the task board.

## Fixes written (16 Dec, 03:00 UTC)
Problems 9, 4 and 5 are fixed and tested on a local copy of the app. The change waits in `patches/` until agents can write to the app's repository. Problems 1, 2, 3, 6, 7 and 8 are still open.

Update 04:00 UTC: problems 1 and 2 are also fixed and tested (patch 0002), and problem 3 turned out to be handled already in the part that matters (the killer stays on the accusation list). Still open: 6, 7, 8, and a read of the 7 passed-on clues listed in `patches/README.md`.

Update 06:00 UTC: problems 6 and 8 fixed (patch 0004), problem 7 closed as intended behaviour, lint clean. All 9 problems now have a tested fix or a decision; all four patches wait for write access to the app's repository.

Update 16 Dec, 06:30 UTC: the owner gave write access to the app's repository and allowed agents to merge there. All fixes were merged as [pull request 1](https://github.com/MakersdeMadera/social-game-platform/pull/1) and the `patches/` folder was removed from this repository. Still owed: run the seed script against the database the app will use, a native read of the new Spanish clue texts, the designer's review, and a browser test of a guest leaving mid-game.
