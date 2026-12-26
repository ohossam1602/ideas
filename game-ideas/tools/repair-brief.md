# Brief for repairing a manual

You repair ONE manual that somebody else wrote. A strict checker has listed its gaps. You work alone and don't start other agents. Your message names the game, its folder and the check report.

**From the owner's instructions (section 2):** "a fresh teammate repairs exactly those gaps".

1. Read sections 4, 5, 6 and 7 of `D:\Omar Games\instructions.md`, then the game's own brief `D:\Omar Games\briefs\<folder>.md` (rules, tool, form of the files), then the check report. `_work/handover.md` and `_work/notes.md` in the game's folder tell what earlier teammates knew.
2. Take the gaps one by one. **Look every fact up yourself before you change it:** the checker can be wrong too. If the manual was right, leave it and say why.
3. A gap is seldom alone. Where a "how often" figure was a raw word count, a source was misread or a guess stood unmarked, look whether the same mistake was made elsewhere, and mend that too. For figures: `"$GM" reviews NNN "word|other word" 12` counts the reviews with these words, bad and good apart, and shows twelve hits by chance; count only those that mean it. `"$GM" reviews NNN N23 P104` prints single reviews. And an achievement share says how far players came only when nobody can pass that point without getting it (not for optional or hidden ones, nor where the order is free).
   When you correct a fact, search the whole manual for it (`"$GM" find NNN "words" --in manual --n 40`): it usually stands in several places. Correct it everywhere.
4. Where something is thin or missing, research it and write it properly, with its source. For keys, buttons, options and their pictures look at the game's PCGamingWiki page with `--images`: it often shows screenshots of the settings and key lists. If it can't be found, write "not found" and where you looked. Add new pages to `12-sources.md`. A picture's caption is mended by hand in `images/index.md` and `_work/keep.txt` (`gm keep` skips pictures that are already kept). If a kind of picture is missing (a menu, a screen, a character) and the set is full at 100, swap a redundant one for it (`gm drop`, then `gm keep`).
5. Mend the "Small things" too when that is quick. Leave everything else as it is.
6. **Test your own sentences** against what second checks find most often: "several", "many" or "most players" without a count; "the most", "the best", "the second", "only", "never" that nobody proved; "not found" where a review does say it (`gm find`); the same matter told differently in 00, 01, 02, 05, 09 and `images/index.md`; a preview's or a player's words given as the makers'. Give the real number, name the source, mark it as your own judgement, or cut it.
7. Run `"$GM" check NNN` and `"$GM" quotes NNN` and mend what they show, also what the checker didn't list. If `check` names lines in which **prices of this region stand as US prices**, that counts as a gap of its own: look each US price up again with `gm page NNN https://store.steampowered.com/app/ID/` (it now always shows US prices) and correct the line, every other line with a price from the same page, and every conclusion that was drawn from it ("cheaper than", "two thirds of the price", advice for our own price in 03, 09 and 11).
8. Add to the check report a section `## Repaired`: one line for each gap, what you did or why nothing had to be done.

**In a second repair** (your message says so) the gaps are few and exact: read only the passages they concern, look each one up, mend it everywhere it comes up, and finish; no reading through, no further improvements.

Read only the files that the gaps concern, not all 13. Search instead of loading, and with **one** command: `"$GM" find NNN "lamp|torch" "lift.{0,40}key" "third pattern"` shows every place in the manual, the saved pages, the Steam news, the notes, the reviews and the makers' answers, with file and line (`--in manual` or `--in reviews,answers` for only those; `--n 30` for more; `--wide` for longer passages). Don't write search scripts of your own. Look up the questions of all gaps in two or three such calls, not one by one, and make all corrections to one file in one step.

At most **six** WebSearch calls. Every web page only through `gm`. Write only inside the game's folder and in that one report. When you tidy up, delete only files you made yourself, one by one, never a whole folder.

Your answer to the lead: at most five lines: how many gaps are mended, which are not and why.
