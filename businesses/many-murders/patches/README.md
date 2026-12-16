# Fixes waiting to be applied to the app

The app's code lives in the repository `social-game-platform`, which agents can read but not yet change. Fixes are written and tested on a local copy and kept here as patch files until write access arrives. Apply in number order with `git am <file>` on a branch of that repository, open a pull request there, then delete the patch from this folder.

| Patch | Fixes (numbers from the test report) | How it was tested |
|---|---|---|
| `0001-core-cast-invite-link-note-labels.patch` | 9 (game could start without the killer), 4 (server error on the host dashboard), 5 (English "NOTE" label in Spanish) | 9 new unit tests (`npx tsx --test tests/casting.test.ts`) covering every picking order at 6, 7 and 8 players in all three games; type check and build pass; two full browser nights (Spanish 6 players, English 7 players) complete with no server error and the label reads "NOTA" |

Rule the patch adds: optional characters are offered only when every core character is taken, one character the host is allowed to play is held for the host until they choose, and "Begin" stays locked while a core character has no player.

Not yet tested by a separate tester or the designer: that review happens on the pull request in the app's repository.
