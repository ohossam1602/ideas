# Result: game 003, PowerWash Simulator

- **Game:** PowerWash Simulator, number 003, Steam 1290000
- **Date:** 27 December 2026
- **State:** `done`. The last check (round 3) says PASS. All web pages were read from the saved copies in `_work`, none live.
- **Start commit:** see `START-COMMIT.txt`

## Steps made

1. **First repair:** all 11 gaps of round 1 mended, and the small things the checker had listed.
2. **Check, round 2:** 4 small gaps.
3. **Second repair:** all 4 gaps mended, and the small things.
4. **Check, round 3 (the last one):** PASS, with 5 small exact corrections.
5. **Corrections put in,** then every changed place looked over by one more fresh helper, who found them right and settled two counts. The form and quote tests were run again at the end: complete, nothing to look at.

Each step was made by a different, fresh helper. Both checks and the look-over were made by helpers who had neither written nor repaired the manual.

## What each check found

| Check | Result | Mended? |
|---|---|---|
| Round 1 (25 December) | 11 gaps; the largest: none of the 41 pack jobs described, 60 pack achievements without a name | all, confirmed in round 2 except for two counts and one wrong row, which came back as gaps of round 2 |
| Round 2 (27 December) | 4 gaps: wrong reviews cited for the weakest pack, players disappointed by a guest world counted too low, 50 stars called a third of the way (it is a quarter), two reviews in the wrong row of a table | all, confirmed in round 3 |
| Round 3 (27 December) | PASS; 5 small corrections in `00`, `08`, `09` (two) and `images/index.md` | all put in and looked over |

The reports are `game-ideas/checks/003-1.md`, `003-2.md` and `003-3.md`.

## Not checked online

No web page could be opened from this computer. Which pages are missing and what they would settle: `notes.md` beside this file, points 1, 3, 4 and 5. What stays "not found" in the manual is listed in `12-sources.md`, section 9.

## Files

- **Deleted pictures (4), please delete them in the repository too:** `images/043-temple-dirty.jpg`, `images/046-helter-skelter-dirty.jpg`, `images/048-private-jet-dirty.jpg`, `images/051-monster-truck-dirty.jpg`. They were small "dirty" pictures; the clean states of all four jobs are still there (044, 047, 049, 053).
- **New pictures (4):** `images/101-obstacle-course-and-red-war-machine.jpg`, `102-burger-car-and-clean-restaurant.jpg`, `103-rabbit-house-with-clock-wall.jpg`, `104-inventor-garden-with-kennel.jpg`. They came from `_work/cand/` (c180, c092, c081, c042), where they no longer lie.
- **Changed in the manual:** all files except `10-similar-games.md`, and `images/index.md`.
- **New besides:** `checks/003-2.md`, `checks/003-3.md`.
- **Changed besides:** `checks/003-1.md` (section "Repaired"), `tools/start/003.md` (now the order of round 3), `tools/state/snap/003/` (the text as it stood before the second repair), and in `_work`: `notes.md`, `keep.txt`, `cand.json`, `requests.tsv` (five failed test requests), `handover.md` (folder paths of an old PC replaced by `<project>`).
- **Not touched, for the owner:** `games/INDEX.md`, line of game 003, still says "checked once, repair open". `claims/003.md` can go once this result is in.

## New line for progress.md

```
| 003 | PowerWash Simulator | games/003-powerwash-simulator | done | zip-003 | 2026-12-27 | Steam 1290000; finished 25.12. 10:41, 1,986 reviews read; check 1: 11 gaps, all mended; check 2: 4 gaps, all mended; check 3 (saved pages only): PASS, 5 small corrections put in and looked over; web pages not reachable, see notes.md; done |
```
