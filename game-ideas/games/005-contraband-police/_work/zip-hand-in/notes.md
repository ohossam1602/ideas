# Notes: problems and blockers, game 005 (Contraband Police)

Written while working, 29 December 2026. Paths are given from the top of the repository.

## 1. No web page could be opened (all steps)

- **What went wrong:** the network of this work place refuses the sites. Tested on 29 December 2026, 16:05 UTC, with `gm page`, before the first repair: `https://store.steampowered.com/app/756800/`, `https://en.wikipedia.org/wiki/Contraband_Police`, `https://www.pcgamingwiki.com/wiki/Contraband_Police`, `https://steamcommunity.com/sharedfiles/filedetails/?id=2949105071`. Each time the proxy answered `connect_rejected, HTTP 403 (this session's network settings don't allow this host)`; `gm` shows it as `robots.txt: ProxyError`. The sites themselves did not refuse us.
- **What was done instead:** as `local-instructions/2-work.md` says, the work rests on the pages, patch notes, reviews and pictures saved in `game-ideas/games/005-contraband-police/_work`. No other way in was tried.
- **Still open:** no fact could be looked up on the live page. What would settle it: a place where these sites are allowed.

## 2. The tools run on Windows only (setting up)

- **What went wrong:** `game-ideas/tools/gm`, `gm.py` and `fixes.py` hold Windows paths, and `gm.py` locks files with `msvcrt`, which only Windows has; `setup_new_pc.py` stops elsewhere.
- **What was done instead:** the tools were copied outside the download folder. In that copy the paths were put right, the file lock uses `fcntl`, the contact sheets use another font, and `fixes.py` also accepts the heading `## Exact corrections (round 3)`, which it would otherwise miss without a warning. No changed tool is in this ZIP.
- **Still open:** nothing.

## 3. Facts that only a live page could settle (both repairs, check rounds 2 and 3)

These are no gaps: the manual says honestly "not found" or names both sides with their dates. The pages could not be opened because of problem 1. Where "found by search" stands, only the title was seen, so whether the page settles the point is not known.

| What is open | Where in the manual | Page that might settle it |
|---|---|---|
| Where the stamps lie, which key or button works them, what a stamped passport looks like | `01` "The decision", `07` sections 2 and 5 | no address known; any page with pictures or a recording of one whole check |
| What decides whether a bribe is noticed, and how high the fine is | `01` "Bribes, trade, pleading people", `03` section 2 | https://steamcommunity.com/app/756800/discussions/0/3829787744080730466/ , https://steamcommunity.com/app/756800/discussions/0/3830917977323909622 (found by search) |
| Whether killing a driver or a policeman ends the game in the current version | `01` section 1 | not found in the saved pages; the game itself would show it |
| The true days of the pleading visitors (three guides disagree) | `02` section 13 | the "Merciful" guides listed at https://steamcommunity.com/app/756800/guides/?browsefilter=toprated (found by search) |
| How the clock on the way back to the post works in detail | `01` "The clocks" | https://steamcommunity.com/app/756800/discussions/0/594014205761296736 , https://steamcommunity.com/app/756800/discussions/0/3787002916505245425 , https://steamcommunity.com/app/756800/discussions/0/4626981285042090502 (found by search) |
| Prices of the police cars; values of Micros, Varila, Sina and the revolver; hiring fees | `02` sections on vehicles, weapons and staff | https://steamcommunity.com/sharedfiles/filedetails/?id=3207360686 |
| Trade prices from a second source | `02`, `03` | https://steamcommunity.com/sharedfiles/filedetails/?id=3361670042 |
| Steam's own shares for 67 of the 93 achievements (26 were saved; for the rest WeMod's figures are used and named) | `02` section 15 | https://steamcommunity.com/achievements/756800 , https://steamcommunity.com/sharedfiles/filedetails/?id=3051274759 |
| Default key for crouching; hours of sleep that fill the perception bar; what lifts the pay for a check from 160 to 200 | `07` section 2, `01` section 2, `03` section 1 | not found in the saved pages; the game itself would show it |

- **What was done instead:** a few web searches in the steps where they were allowed. They gave titles only and settled nothing.

## 4. Central rules were missing or wrong, and check 1 had not noticed most of them (check round 2, second repair)

- **What went wrong:** the first check found that the decision over a car (green stamp, red stamp, arrest) was never described. The second check then found more of the same kind: the ways to lose and what happens when a clock runs out, the price of working into the night (no sleep, no comparing tool), how a bribe comes about and what it costs, three rules that later patches had changed, and who is hired and who is there from the start.
- **What was done instead:** all of it was looked up in the saved guides, patch notes and reviews, written into `01`, and told the same way in `00`, `02`, `03`, `06`, `07`, `08`, `09` and `11`. The last checker tested each point again: right, and the same everywhere.
- **Still open:** only what stands under number 3.

## 5. "How often" figures that did not hold (both repairs)

- **What went wrong:** in `09`, "do everything myself" was counted twice (87, now at least 54), price was too low (79, now at least 102), co-op too high (45 positive reviews, now 33), and the figure for motion sickness also held tired eyes.
- **What was done instead:** counted again by reading the hits; the way of counting stands at the top of `09`. The figures were corrected in `03`, `04`, `07` and `09`.
- **Still open:** figures with "about" or "at least" stay counts by reading word hits, not a full second reading of all 1,958 reviews. The first five points of `09` and of `08` were tested on samples (192 negative, 100 positive reviews) and hold.

## 6. Folder paths of the old PC and of a person in the writer's handover (packing)

- **What went wrong:** `_work/handover.md` named the project folder of the old PC, and twice a scratch folder with the name of a user account; no folder path of a person may go into the ZIP.
- **What was done instead:** the project path was shortened to `game-ideas`, the two mentions of the personal folder were taken out, and a closing note was added at the end of the file. Nothing else in it was changed.
- **Still open:** the old version, with both paths, is still in the repository until this one replaces it, and its history keeps it. `game-ideas/tools/start/005.md` still holds the order for the first repair; it was not changed and is therefore not in the ZIP.

## 7. Small things of the last check that were left as they are

They are named at the end of `_work/notes.md` and under "Small things" in `game-ideas/checks/005-3.md`. By the rules only the exact corrections go in after a PASS. None of them would lead a designer astray.
