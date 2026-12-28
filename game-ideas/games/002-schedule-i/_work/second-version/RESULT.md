# Result: game 002, Schedule I

- **Game:** Schedule I, number 002, Steam 3164500
- **Date:** 26 December 2026
- **State:** `done`. The last check (round 3) says PASS. All web pages were read from the saved copies in `_work`, none live.
- **Start commit:** see `START-COMMIT.txt`

## Steps made

1. **Check, round 2:** 8 gaps. 13 of the 14 gaps of round 1 were really mended; the growing time was still wrong at its lower end.
2. **Second repair:** all 8 gaps mended, and the small things the checker had listed.
3. **Check, round 3 (the last one):** PASS, with 3 small exact corrections.
4. **Corrections put in:** the 3 rows of the last checker, word for word, with `fixes.py`. The form check was run again afterwards and is complete.

Each step was made by a different, fresh helper. Both checks were made by helpers who had neither written nor repaired the manual.

## What each check found

| Check | Result | Mended? |
|---|---|---|
| Round 1 (25 December) | 14 gaps | all; one of them (growing time) only fully in the second repair |
| Round 2 (26 December) | 8 gaps: crashes and low speed counted far too low (the most important), a missing sentence in the mixing rule, the fee of dealer Wei Long, the limit of the first mixing station, growing time, the best price of plant mixes, "student" without a source, lines on the dealers and a trust step called "not found" | all, confirmed in round 3 |
| Round 3 (26 December) | PASS; 3 small corrections: one line each in `02`, `06` and `09` | all three put in |

The reports are `game-ideas/checks/002-1.md`, `002-2.md` and `002-3.md`.

**The order of the points in `09` changed**, because points 4 to 9 were counted again by reading: 4 crashes and low speed (155 of 1,000), 5 updates (about 140), 6 nothing to buy or do at the end (about 135), 7 workers (105), 8 nothing is at risk (70), 9 the rival family (about 50). All references in the manual were changed with it.

## Not checked online

No web page could be opened from this computer. These would have been needed:

- https://store.steampowered.com/app/3164500/ : today's price, score and player numbers
- https://www.bisecthosting.com/blog/schedule-1-drug-dealers-unlock-regions-how-to-get and https://www.schedule1wiki.org/dealers : whether Wei Long's 4,000 dollars still hold in version 0.4.8
- https://schedule-1-calculator.com/blog/mastering-the-mixing-in-schedule-1 : whether 10 pieces and 60 game minutes for the first mixing station still hold in version 0.4.8

Points that stay "not found" in the manual are listed in `02`, section 32, and at the end of `12`. More on everything open: `notes.md` beside this file.

## Files

- **Deleted or renamed:** none.
- **Changed in the manual:** `01` to `09`, `11`, `12` and one line of `images/index.md` (picture 092). `00`, `10` and all 100 pictures are as they were.
- **New:** `checks/002-2.md`, `checks/002-3.md`, `_work/counts-second-repair.txt` (the numbers of the reviews counted for points 4 to 9), `tools/state/snap/002/` (the text as it stood before the second repair).
- **Changed besides:** `tools/start/002.md` (now the order of round 3), `_work/notes.md`, `_work/keep.txt` (picture 092), `_work/requests.tsv` (two failed test requests), `_work/handover.md` (folder paths of an old PC replaced by `<project>`).
- **Not touched, for the owner:**
  - `games/INDEX.md`, line of game 002: it still says "repaired, second check open".
  - `games/LESSONS.md`, the idea "a goal that stays open when the shop runs by itself" names `002-09-4`; after the new order it is `002-09-6`.
  - `claims/002.md` can go once this result is in.

## New line for progress.md

```
| 002 | Schedule I | games/002-schedule-i | done | zip-002 | 2026-12-26 | Steam 3164500; finished 25.12. 09:48, 1,991 reviews read; check 1: 14 gaps, all mended; check 2: 8 gaps, all mended; check 3 (saved pages only): PASS, 3 small corrections put in; web pages not reachable, see notes.md; done |
```
