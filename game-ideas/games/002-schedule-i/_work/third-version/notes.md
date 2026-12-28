# Notes: problems and blockers, game 002 (Schedule I)

Written while working, 2026-12-28.

## 1. Web pages can't be opened from here
- **What went wrong:** before check 2, a test of the shared tool (`gm page`) with three addresses failed: https://store.steampowered.com/app/3164500/ , https://en.wikipedia.org/wiki/Schedule_I_(video_game) , https://schedule-1-calculator.com/customers . Message each time: "connect_rejected, HTTP 403 (this session's network settings don't allow this host)". The sites themselves didn't refuse; the computer this Claude works on isn't allowed to reach them.
- **What was done instead:** as `2-work.md` says, the checks work from the pages, Steam data, reviews and pictures saved in `_work`. No other way to the pages was tried; the only web use was the searches the briefs allow, one in check 2 and one in the second repair (titles only, no page opened).
- **Still open:** nothing could be looked up live. What would settle it: a run on a computer with open web access.

## 2. The tools are made for Windows
- **What went wrong:** `gm`, `gm.py`, `start.py` and `fixes.py` hold fixed Windows paths and use Windows file locks; `setup_new_pc.py` stops on anything but Windows.
- **What was done instead:** a copy of the tools and briefs outside the download folder, with the paths, the file locks and the font put right there. The tools in the repository are unchanged, and the changed copy is not in this ZIP.
- **Still open:** nothing.

## 3. Was 002 perhaps handed in before?
- **What went wrong:** there was no `DELIVERED.txt`, no older download and no `002-result.zip` where this Claude works. Earlier chats of the person could not be searched.
- **What was done instead:** 002 was taken, because `claims/002.md` keeps it for the Claude without GitHub and `progress.md` shows it as `checking`, not `done`.
- **Still open:** if a ZIP for 002 already came in from another chat, there are two versions to compare.

## 4. What check 2 couldn't do
- **What went wrong:** in check 2 no page could be opened live (see 1), and `gm changes` had no "before" copy from the first repair.
- **What was done instead:** every fact was tested against the pages, Steam data, reviews and pictures saved on 25 December 2026, and the repaired files were read whole. One web search was used.
- **Still open:** prices, scores, player numbers and patch notes may have moved since 25 December 2026. What would settle it: one look at the live pages named in `12-sources.md`.

## 5. What the second repair couldn't look up
- **What went wrong:** pages that hold a missing detail can't be opened here (see 1).
- **What was done instead:** the manual says "not found" there, or marks the point as weakly proven.
- **Still open:**
  - the full list of the rival family's ambush points: a map picture on https://gamerblurb.com/articles/schedule-1-cartel-ambush-locations-map-how-they-work
  - whether the pause menu has an export button too: the game itself or a picture of that menu.

## 6. One gap of check 2 was wrong
- **What went wrong:** check 2 (gap 7) wanted the sentence on export and import in the main menu weakened. The makers' post of 2025-05-22 in `_work/steam/news.md` says they are in the main menu.
- **What was done instead:** the sentence stays and now names that post.
- **Still open:** nothing.

## 7. Corrections after the last check were not checked again
- **What went wrong:** check 3 passed the manual but named seven small exact corrections (one more than the check brief's guide of six) and a few small things.
- **What was done instead:** `fixes.py` put in all seven, word for word as the checker wrote them. Two of the small things were put in by hand: `06-sound-and-music.md`, section 8, point 4 (a gender nobody had stated), and `07-controls-and-interface.md`, section 5, row "Dealers" (the review P430 was misread). `gm check` says afterwards that the form is complete.
- **Still open:** nobody has looked at these nine places again. Two small things were left as they are: one more way to bring the rival family's influence down, named by a single player (N446, for `01-gameplay.md`, section 25), and what the green and white building in picture 071 is.

## 8. Small programs are not in the ZIP
- **What went wrong:** the reports and `_work/notes.md` name test programs in `_work/tmp/` (such as `rep2_mix.py`). `3-hand-in.md` allows only text and pictures and no `tmp/`.
- **What was done instead:** they were left out. What they showed stands in the reports: 56 of the 59 mixes come out by the manual's rule.
- **Still open:** nothing.
