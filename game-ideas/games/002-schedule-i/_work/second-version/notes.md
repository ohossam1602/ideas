# Notes: problems and blockers, game 002 (Schedule I)

1. **Web pages could not be opened (all steps).** This computer's network settings refused both sites that were tried: `https://store.steampowered.com/app/3164500/` and `https://www.pcgamer.com/games/sim/best-schedule-1-mixing-recipes-guide/`. The tool said `NOT DONE: ProxyError at store.steampowered.com` and `NOT DONE: ProxyError at www.pcgamer.com`; the network said `connect_rejected, HTTP 403 (this session's network settings don't allow this host)`.
   - Done instead: the checks used the pages, Steam data and reviews saved in `_work`, as `2-work.md` allows.
   - Still open: no page was looked up live again, so anything that changed after 25 December 2026 is not seen. A look at the live pages from a PC with free internet access would settle it.
2. **The tools are made for Windows (setting up).** `tools/setup_new_pc.py` stops with `STOP: the tools work on Windows only.` (read in its code, not run).
   - Done instead: the tools were copied outside the repository, the paths put right there, and the Windows file lock (`msvcrt`) replaced by the Linux one (`fcntl`). No tool is in this ZIP.
   - Still open: nothing.
3. **Four more pages would have been useful (checks 2 and 3, second repair).** Nothing was fetched for them, because of point 1:
   - `https://www.bisecthosting.com/blog/schedule-1-drug-dealers-unlock-regions-how-to-get` and `https://www.schedule1wiki.org/dealers`: whether dealer Wei Long still costs 4,000 dollars in version 0.4.8. The pages saved on 25 December both say so; the manual now gives 4,000.
   - `https://schedule-1-calculator.com/blog/mastering-the-mixing-in-schedule-1`: whether the first mixing station still takes 10 pieces and 60 game minutes in version 0.4.8. The saved page says so; the manual gives it with that source.
   - `https://store.steampowered.com/app/3164500/`: today's price, score and player numbers. The manual shows those of the day named beside each figure.
   - Would settle it: open these pages once, or look in the game.
4. **Sites that refused the writers on 25 December stay unread (from the earlier work, still open).** Among them the two large player wikis, HowLongToBeat, Metacritic and the Steam guides; all are listed in `12-sources.md`.
   - Done instead: other sources; what they don't give is written as "not found" (`02-content.md`, section 32, and `12-sources.md`).
   - Still open: the names of the two lowest trust steps, the looks of Jane Lucero, Wei Long and Leo Rivers, the button for using one's own goods, arrest fines, tattoos, and pictures of the five screens and places named in `images/index.md`. An hour in the game itself would settle nearly all of it.
5. **No earlier copy to compare with (check 2).** `gm changes 002` had nothing for the first repair: `tools/state/snap/002` is not in the repository.
   - Done instead: the checker read all 13 files and the picture list whole. Before the second repair a copy was made; it is in this ZIP under `game-ideas/tools/state/snap/002/`, and check 3 used it.
   - Still open: nothing.
6. **Three mixes don't come out by the mixing rule (02-content.md, 8b).** The rule in 8a, carried out by a script, gives 56 of the 59 listed mixes. The other three come from the PC Gamer guide: in two (169 and 182 dollars) one printed effect doesn't fit the printed price, and the third (233 dollars) comes out as 247.
   - Done instead: the three rows are marked in the manual.
   - Still open: whether the guide or the rule list is wrong. Mixing these three once in the game would settle it.
7. **The last corrections were not checked again (after check 3).** The last checker's three exact corrections (one line each in `02`, `06` and `09`) went in with `fixes.py`, word for word.
   - Done instead: for those in `02` and `06` the lead read the sources they name in the saved pages, and they fit; the one in `09` only takes out a writer's name. The form check was run again: complete.
   - Still open: nothing that matters.
8. **A folder path of an old PC stood in `_work/handover.md` and in the written order `tools/start/002.md` (packing).** In this ZIP it is replaced by `<project>`, because no folder path of a person may go in. If the order is needed again, `start.py 002` writes it afresh.
