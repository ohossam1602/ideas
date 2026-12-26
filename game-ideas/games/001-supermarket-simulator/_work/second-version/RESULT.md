# Result: game 001, Supermarket Simulator

- **Game:** Supermarket Simulator, number 001, Steam 2670630
- **Date:** 26 December 2026
- **State:** `done`. The last check (round 3) says PASS. All web pages were read from the saved copies in `_work`, none live.
- **Start commit:** see `START-COMMIT.txt`

## Steps made

1. **Check, round 2:** 8 gaps. All 15 gaps of round 1 are really mended.
2. **Second repair:** all 8 gaps mended, and the small things the checker had listed.
3. **Check, round 3 (the last one):** PASS, with 3 small exact corrections.
4. **Corrections put in:** the 3 rows of the last checker, word for word, with `fixes.py`. The form check was run again afterwards. Nobody has checked these three lines again since; a sample of the reviews behind them was read and fits.

Each step was made by a different, fresh helper. Both checks were made by helpers who had neither written nor repaired the manual.

## What each check found

| Check | Result | Mended? |
|---|---|---|
| Round 1 (25 December) | 15 gaps | all, confirmed in round 2 |
| Round 2 (26 December) | 8 gaps: achievement shares read as progress (the most important), hours for all achievements, count of players who love order, the maker's denial about machine-made pictures, the 750 $ speakers, advice on the delivery fee, two reviews misread, price of coloured shelves | all, confirmed in round 3 |
| Round 3 (26 December) | PASS; 3 small corrections: two counts in `09`, one review reference in `01` | all three put in |

The reports are `game-ideas/checks/001-1.md`, `001-2.md` and `001-3.md`.

## Not checked online

No game or press page could be opened from this computer. These pages would have been needed:

- https://steamcommunity.com/stats/2670630/achievements/ : names of the first three achievements and the day of each of the other twelve. The manual says that its dating is worked out from reviews and the patch note of 1 May 2025.
- https://store.steampowered.com/app/2670630/?cc=us : whether the shop page carries a notice about AI today. The page saved on 25 December has none.
- The Steam discussions on wrong change (https://steamcommunity.com/app/2670630/discussions/): how it is taken back, and by which key.
- Today's figures of the rivals and of SteamCharts, and whether the picture addresses still work.

Points that stay "not found" in the manual are listed in `02`, section 14, and in `12`, part 10. More on everything open: `notes.md` beside this file.

## Files

- **Deleted or renamed:** none.
- **Changed in the manual:** `00`, `01`, `02`, `03`, `04`, `06`, `07`, `08`, `09`, `12` and one line of `images/index.md` (picture 061). `05`, `10`, `11` and all 100 pictures are as they were.
- **New:** `checks/001-2.md`, `checks/001-3.md`, `tools/state/snap/001/` (the text as it stood before the second repair).
- **Changed besides:** `tools/start/001.md` (now the order of round 3), `_work/notes.md`, `_work/requests.tsv` (one failed test request), `_work/handover.md` (one folder path on an old PC taken out).
- **Not touched, for the owner:** the line of game 001 in `games/INDEX.md` still says "repaired, second check open".

## New line for progress.md

```
| 001 | Supermarket Simulator | games/001-supermarket-simulator | done | aebc0a332ac424ada | 2026-12-26 | Steam 2670630; finished 25.12. 10:12, 2,096 reviews read; check 1: 15 gaps, all mended; check 2: 8 gaps, all mended; check 3 (saved pages only): PASS, 3 small corrections put in; done |
```
