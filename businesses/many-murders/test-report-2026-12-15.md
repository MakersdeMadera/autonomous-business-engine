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

Not yet done: a play-through in a real browser on phone sizes, the designer's review, and any test with real people.

## Problems found by the simulation
1. **Clues held by the two optional characters are lost when they are not played.** In all three games the optional characters hold clues marked as critical (Blackwood: `finch-warning`, `poppy-chemist`; Omerta: `franca-message`, `joey-diner`, `franca-deadline`; Midnight Count: `eddie-timing`, `bunny-corridor`). With 6 players none of them reaches anyone; with 7, one character's clues are lost. The engine marks them as delivered, and the app silently drops deliveries for characters nobody plays. Whether each mystery can still be solved without them has to be checked story by story.
2. **When a guest drops out, their clues for later acts are handed to another player at once**, not when that act opens. Example: Blackwood, a drop-out in act 1 hands over `vivienne-handwriting`, which belongs to act 3.
3. **Nothing special happens if the culprit drops out.** Their clues move, but the story then has no guilty player in the room.

## Database
Tables created in the engine's Supabase project in a separate schema `many_murders` (not reachable through the public API). No game data loaded yet: the seed script needs a direct database connection, which the cloud session does not have.

## Next
Tasks 27 to 31 on the task board.
