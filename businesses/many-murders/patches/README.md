# Fixes waiting to be applied to the app

The app's code lives in the repository `social-game-platform`, which agents can read but not yet change. Fixes are written and tested on a local copy and kept here as patch files until write access arrives. Apply in number order with `git am <file>` on a branch of that repository, open a pull request there, then delete the patch from this folder.

| Patch | Fixes (numbers from the test report) | How it was tested |
|---|---|---|
| `0001-core-cast-invite-link-note-labels.patch` | 9 (game could start without the killer), 4 (server error on the host dashboard), 5 (English "NOTE" label in Spanish) | 9 new unit tests (`npx tsx --test tests/casting.test.ts`) covering every picking order at 6, 7 and 8 players in all three games; type check and build pass; two full browser nights (Spanish 6 players, English 7 players) complete with no server error and the label reads "NOTA" |
| `0002-stand-in-for-absent-characters-clues.patch` | 1 (clues of unplayed optional characters were lost), 2 (drop-out handed over later acts' clues at once), part of 3 | 12 new unit tests (`npx tsx --test tests/*.test.ts`, 21 pass in total) over all three games at 6 and 7 players and every core drop-out; type check and build pass; two full browser nights (Blackwood 6 players Spanish, Omerta 7 players English) complete, and the database shows the absent characters' clues delivered to a stand-in |
| `0003-absent-characters-clue-text.patch` | Tester's finding on patch 0002: the 7 passed-on clues were written to "you" (the absent character) and read wrongly in another player's hands | Each of the 7 clues now has a second version written as a note or message from the absent character, in English and Spanish; 3 new unit tests require one for every essential clue of an optional character (24 pass in total); type check and build pass; two browser nights at 6 players (Midnight Count Spanish, Omerta English) complete and the database shows the new texts delivered. After applying, run the seed script again so the stored game data is updated |
| `0004-small-fixes-lint-test-command.patch` | 6 (host shown as "sin confirmar"), 8 (disabled "soon" button), the 2 lint errors and 1 warning from the first test, and adds `npm test` | Lint now reports 0 problems; type check, build and 24 unit tests pass; one full browser night (Blackwood, 8 players, Spanish) completes through the reveal with no errors |

Rule patch 0001 adds: optional characters are offered only when every core character is taken, one character the host is allowed to play is held for the host until they choose, and "Begin" stays locked while a core character has no player.

Not yet tested by a separate tester or the designer: that review happens on the pull request in the app's repository.

Rule patch 0002 adds: an essential clue whose owner is not at the table goes to another player when its act opens, with a line saying whose knowledge it is. It never goes to the killer or another hidden role while anyone else is available.

Known limits of patch 0002, for the tester:
- Fixed by patch 0003: clues of characters who were never at the table. Still as before: when a guest leaves mid-game, their clues are passed on as written for them, under the line "before leaving, they confided something to you".
- The new clue texts were written by the same agent that found the problem. A native Spanish read and the designer's pass are still owed.
- A drop-out during a live game was tested by unit tests only, not in the browser.
- Problem 3 (the killer leaves mid-game): checked in the code that the killer stays on the accusation list and their essential clues move to others, so the night can still be solved. Nobody then plays the killer; whether that is still fun needs a real group.

Problem 7 (a guest's typed name replaces the name the host entered) is not a fault: the invitation shows the host's name for the guest already filled in and lets the guest correct it. Closed without a change.

With patches 0001 to 0004 every problem in the test report has a fix or a decision. What the patches do not cover: the simulation script still lives in this repository and is not yet part of the app's own tests; nothing has been tested by a separate tester, the designer or real people.
