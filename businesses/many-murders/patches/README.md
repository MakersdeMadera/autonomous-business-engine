# Fixes waiting to be applied to the app

The app's code lives in the repository `social-game-platform`, which agents can read but not yet change. Fixes are written and tested on a local copy and kept here as patch files until write access arrives. Apply in number order with `git am <file>` on a branch of that repository, open a pull request there, then delete the patch from this folder.

| Patch | Fixes (numbers from the test report) | How it was tested |
|---|---|---|
| `0001-core-cast-invite-link-note-labels.patch` | 9 (game could start without the killer), 4 (server error on the host dashboard), 5 (English "NOTE" label in Spanish) | 9 new unit tests (`npx tsx --test tests/casting.test.ts`) covering every picking order at 6, 7 and 8 players in all three games; type check and build pass; two full browser nights (Spanish 6 players, English 7 players) complete with no server error and the label reads "NOTA" |
| `0002-stand-in-for-absent-characters-clues.patch` | 1 (clues of unplayed optional characters were lost), 2 (drop-out handed over later acts' clues at once), part of 3 | 12 new unit tests (`npx tsx --test tests/*.test.ts`, 21 pass in total) over all three games at 6 and 7 players and every core drop-out; type check and build pass; two full browser nights (Blackwood 6 players Spanish, Omerta 7 players English) complete, and the database shows the absent characters' clues delivered to a stand-in |

Rule patch 0001 adds: optional characters are offered only when every core character is taken, one character the host is allowed to play is held for the host until they choose, and "Begin" stays locked while a core character has no player.

Not yet tested by a separate tester or the designer: that review happens on the pull request in the app's repository.

Rule patch 0002 adds: an essential clue whose owner is not at the table goes to another player when its act opens, with a line saying whose knowledge it is. It never goes to the killer or another hidden role while anyone else is available.

Known limits of patch 0002, for the tester:
- The clue text is passed on as written for its original owner. Each of the 7 affected clues needs a read in both languages to check it still makes sense in someone else's hands (Blackwood `finch-warning`, `poppy-chemist`; Omerta `franca-message`, `joey-diner`, `franca-deadline`; Midnight Count `eddie-timing`, `bunny-corridor`).
- A drop-out during a live game was tested by unit tests only, not in the browser.
- Problem 3 (the killer leaves mid-game): checked in the code that the killer stays on the accusation list and their essential clues move to others, so the night can still be solved. Nobody then plays the killer; whether that is still fun needs a real group.
