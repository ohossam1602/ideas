# Notes of game 002, Schedule I: problems and blockers

1. **Web pages could not be opened (setup, 2026-12-28).** The network settings of the computer this work ran on let the tool reach none of the pages tried: `store.steampowered.com`, `raijin.gg`, `en.wikipedia.org`, `schedule-1-calculator.com` and `www.pcgamer.com`. The message was `connect_rejected, HTTP 403 (this session's network settings don't allow this host)`. The sites themselves did not refuse.
   - Done instead: as `local-instructions/2-work.md` says, the checks worked from what is saved in `_work`. The second repair did too. Web searches (two in each of the three steps) served only as hints. The five false "refused" lines were taken out of `_work/requests.tsv` again.
   - Still open: three points stay "not found" in the manual. `RESULT.md` lists them with the pages that could settle them. A computer with open web access is needed.
2. **The tools run on Windows only (setup).** `tools/setup_new_pc.py` stops with "the tools work on Windows only", and `gm.py` uses fixed paths, a Windows font and Windows file locks.
   - Done instead: a copy outside the download got Linux paths, locks and font. In that copy the exception from robots.txt for `api.steampowered.com` was also taken out. No review was fetched. The copy is not in this ZIP.
   - Still open: nothing.
3. **No "before" copy of the first repair (check round 2).** `tools/state/snap/002/` was not in the repository, so `gm changes 002` could not show what the first repair had changed.
   - Done instead: the second checker read all 13 files and `images/index.md` whole and tested every gap of `checks/002-1.md` again. A copy was made before the second repair and is in this ZIP.
   - Still open: nothing.
4. **One figure of check 1 was itself wrong (check round 2).** `checks/002-1.md`, gap 5, gives 3.5 minutes as the shortest growing time. The source it rests on goes down to about 2.2 with the speed additive.
   - Done instead: mended in 01, 02 and 03. The old report was left as it was.
   - Still open: nothing.
5. **The first mixing station's limit rests on one source (second repair).** 10 pieces and 60 game minutes stand only in the calculator site's blog. One player reports that a 20-piece batch can take a whole game day.
   - Done instead: the manual says both.
   - Still open: a second source. The pages are in `RESULT.md`.
6. **One printed mix doesn't fit the game's price rule (second repair).** The calculator site's blog puts a Sour Diesel chain at "over $200"; the manual's rules give 105. For 14 of the 21 new mixes the sources give only the order of ingredients, so price and effects are our own calculation.
   - Done instead: marked so in `02-content.md`, section 8b.
   - Still open: a look at the live calculator would settle it.
7. **Reviewers' names and folder paths in the working notes (packing).** `_work/notes.md` and `_work/handover.md` held names of press writers, which `instructions.md`, section 5, forbids. `handover.md` and `tools/start/002.md` also held folder paths of the old PC.
   - Done instead: taken out of these files. One name was also taken out of the "before" copy of file 09 and is marked there.
   - Still open: `tools/start/002.md` now has paths relative to `game-ideas/`; `start.py` writes the usual ones again if it is run.
8. **Small things left after the last check (check round 3).** `checks/002-3.md`, "Small things", lists a few details from single reviews that could be added. The checker didn't count them as gaps.
   - Done instead: left as they are, because a change after the last check would not be checked by anybody.
   - Still open: they can be added at any later repair.
