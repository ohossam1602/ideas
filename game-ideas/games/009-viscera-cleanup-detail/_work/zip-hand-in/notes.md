# Notes: problems and blockers, game 009 (Viscera Cleanup Detail)

Written while working, 29 December 2026. Paths are given from the top of the repository.

## 1. No web page could be opened (all steps)

- **What went wrong:** the network of this work place refuses the sites. Tested on 29 December 2026 with `gm page` before check round 2: `https://store.steampowered.com/app/246900/`, `https://en.wikipedia.org/wiki/Viscera_Cleanup_Detail`, `https://www.pcgamingwiki.com/wiki/Viscera_Cleanup_Detail`, `https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/VisceraCleanupDetail`. Each time the proxy answered `connect_rejected, HTTP 403 (this session's network settings don't allow this host)`; `gm` shows it as `robots.txt: ProxyError`. The sites themselves did not refuse us.
- **What was done instead:** as `local-instructions/2-work.md` says, the work rests on the pages, patch notes, reviews and pictures saved in `game-ideas/games/009-viscera-cleanup-detail/_work`. No other way in was tried.
- **Still open:** no fact could be looked up on the live page. What would settle it: a place where these sites are allowed.

## 2. The tools run on Windows only (setting up)

- **What went wrong:** `game-ideas/tools/gm`, `gm.py` and `fixes.py` hold Windows paths, and `gm.py` locks files with `msvcrt`, which only Windows has; `setup_new_pc.py` stops elsewhere.
- **What was done instead:** the tools were copied outside the download folder. In that copy the paths were put right, the file lock uses `fcntl`, and the contact sheets use another font. Nothing else was changed, and no changed tool is in this ZIP.
- **Still open:** nothing.

## 3. No "before" copy of the first repair (check round 2)

- **What went wrong:** `gm changes 009` needs `game-ideas/tools/state/snap/009`, which is not in the repository. The download gives all files the same date, and the repository's history begins on 26 December 2026, a day after that repair. So the lines that the first repair changed can't be listed.
- **What was done instead:** the checker of round 2 read all 13 files whole.
- **Still open:** nothing.

## 4. Facts that only a live page could settle (check rounds 2 and 3, second repair)

These are no gaps: the manual says honestly "not found" or gives both figures. The pages could not be opened because of problem 1.

| What is open | Where in the manual | Page that might settle it |
|---|---|---|
| Below which mark one is fired: 80% (Steam guide, one player) or 75% (Wikipedia) | `01` "The marks", `03` "The result and what it brings", `12` | https://steamcommunity.com/app/246900/discussions/0/1743355067113213239 (found by its title only) |
| How much each duty (dirt, holes, first-aid kits and so on) weighs in the mark | `01`, `02`, `03` | https://steamcommunity.com/sharedfiles/filedetails/?id=1630074292 , https://steamcommunity.com/app/246900/discussions/0/1608274347730711692 |
| How much each further player shortens the par time in speed mode | `02` "Modes and rules" and "What is missing here", `03` | not found in the saved pages; the game itself would show it |
| Whether a gamepad has a button for walking slowly | `07` "Gamepad" | not found in the saved pages; the game's settings or its file `udkinput.ini` would show it |

- **What was done instead:** three web searches in all (two in check round 2, one in check round 3). They gave only titles and settled nothing.

## 5. The scoring rule was wrong at the heart of the manual (check round 2, second repair)

- **What went wrong:** `01`, `03` and `09` said "cleaning alone gives 70 to 80%", and below 80% one is fired. The sources they named don't say it: basic duties alone lead to about 100%, and stacking, name chips and reports are a bonus. Check round 1 had not noticed it.
- **What was done instead:** corrected in `01`, `02`, `03`, `09`, `12` and one picture caption; the other files were searched and rest nowhere on the old rule. The last checker tested it again: right, and the same everywhere.
- **Still open:** only the exact weights, see number 4.

## 6. The old PC's folder path in the writer's handover (packing)

- **What went wrong:** `_work/handover.md` named the project folder of the old PC in 38 lines and once a folder with the name of a user account; no folder path of a person may go into the ZIP.
- **What was done instead:** the path was shortened to `game-ideas` in that file, the sentence with the account's folder was taken out, and a closing note was added at its end. Nothing else in it was changed.
- **Still open:** the old version of this file, with both paths, is still in the repository until this one replaces it, and its history keeps it. `game-ideas/tools/start/009.md` still holds the order for check round 2; it was not changed and is therefore not in the ZIP.

## 7. The corrections tool didn't know the heading "(round 3)" (after the last check)

- **What went wrong:** the brief lets the checker write `## Exact corrections (round 3)`, but `fixes.py` looks for the bare heading `## Exact corrections` and would have made 0 of 0 corrections without a warning.
- **What was done instead:** the copy outside the download folder accepts both. All 5 corrections were made; the three about pictures were also put into `_work/keep.txt` by hand.
- **Still open:** `game-ideas/tools/fixes.py` in the repository still has the narrow search. Whoever runs it after a check round 3 should look whether it names the right number of corrections.

## 8. Small things of the last check that were left as they are

They are named at the end of `_work/notes.md` and under "Small things" in `game-ideas/checks/009-3.md`. By the rules only the exact corrections go in after a PASS. None of them would lead a designer astray.
