import sys; sys.path.insert(0,'/home/user/gmwork/games/091-grounded/_work/tmp')
from fixlib import apply
apply([('_work/notes.md','- Folders 084, 085, 087, 088 had no finished manual to compare with (2026-12-29).\n',
"""- Folders 084, 085, 087, 088 had no finished manual to compare with (2026-12-29).
- First repair, 2026-12-29:
  - Steam keeps the first date when a review is changed later, and raw.jsonl has no date of change. `_work/tmp/upd.py` lists the suspects (flag "early_access": false before 27 Sept 2022, or words such as "Grounded 2", "Update"). Because of that the higher repair costs stood under 0.8 (30 March 2021), though N96 and N100 complain on 10 and 18 March: now under 0.7, marked as our conclusion. N98's text is of 2022, N297's of after November 2023.
  - Numbers with the wrong letter: P567 was N567, P630 was N630 (08). Cites that didn't hold the sentence: P326 (never got sick), P549 (praises chest signs, says nothing on achievements), N265 (lost saves, not raids), N632 (no quarter of an hour), N18 and N109 (Minecraft isn't half the price), P262 (only wants to ride). All mended after a pass over every cite of 01 to 10 with `todo.py` and `todo2.py`.
  - Month shares had been cut off, not rounded (95.6 % stood as 95 %); all recalculated from review-history.tsv.
  - Row of the check that I put in with other words: P680 says the ninth playthrough AT MOST, not at least.
  - Chinese, Japanese and Korean reviews count playthroughs, others loops: always turn the number into loops (01, section 16).
  - Three more web searches (chips, mutations, composer) gave titles only: no number of chips, no list, no composer. One search of the four allowed is unused.
  - The search tool grep breaks here on Chinese or Cyrillic text with patterns like `.{0,80}`; use `_work/tmp/s.py` or `kw.py`.
  - Searched in all languages and in the posts, still nothing: number of chips and Duper Discs, full list of chip goods, mutations and switches, Termite King, effect of the Fire Ant and Infected Broodmother suits, whether Creative and Playgrounds give achievements, key of the map, what V does, composer, head count, copies sold.
""")])
s=open('/home/user/gmwork/games/091-grounded/_work/notes.md',encoding='utf8').read().rstrip('\n')
s+="""

## State 2026-12-29 (first repair)
- All 15 gaps and 61 rows of `checks/091-1.md` worked in, the three pieces to be written too (01 sections 10 and 16, 03 section 3 table "What opens what"). savepart run once, in the middle ("saved on GitHub").
- Next: second check. The places marked "(guess" and "not found" were all searched once more; web pages would be needed for the rest.
"""
open('/home/user/gmwork/games/091-grounded/_work/notes.md','w',encoding='utf8').write(s)
r='/home/user/gmwork/checks/091-1.md'
t=open(r,encoding='utf8').read()
assert '## Repaired' not in t
t=t.rstrip('\n')+"""

## Repaired

First repair, 29 December 2026, by a teammate who had neither written nor checked. Each of the 61 rows was held against the whole review, the post or the picture before it went in. Three web searches (titles only) settled nothing.

1. Turrets: mended in `01` (sections 11 and 15), `02`, `09`-12; `11`, improvement 15, now answers with traps that work by themselves. N297 names no year any more: its text speaks of Playgrounds, so it is younger than its date.
2. Loops: head paragraph "How loops are counted here" in `01`, section 16; `00`, `02`, `03`, `08`, `09` and `12` say loop and playthrough side by side. The false dispute in `12` is gone.
3. State since 1.4.7: mended in `01`, `03` (sections 6, 8, 9) and `09`-15, the older form with its date beside it. P762 still dies in three or four blows after it.
4. Building support: `01`, section 10, point 4 written anew (what the game shows, when it comes too late, the option "structure integrity", off at the start); `09`-22, `11` improvement 24 and `12` follow.
5. Endings and report card: rows in (`05`).
6. Creatures and Oak Lab without a source: out of `02`; "worms" stays with P142.
7. Armour: rows in. Added: Koi is tier 2 and light (N684), Roly Poly tier 3 (P492).
8. Perfect block and screen of picture 013: rows in (`04`, `07`); the wrench in the hand, key V and the three dots are described now.
9. Bosses: Mantis gear, lures, "Mini Mantis", ladybird larvae in. The spelling is "Mouldy Haogie" in P415; that it is the lure of the Infected Broodmother is marked as a guess.
10. Switches of a custom game: all that you name are in, with their sources.
11. What opens what: a table in `03`, section 3, with all links that posts and reviews name. The full list of chips and goods was not found.
12. Updates 0.3, 0.13.1, 1.2.2, 1.4.2, 1.4.6, 1.4.7: in `03`, section 10, and in the rules of `01` and `02`.
13. Dirty water, healing time, P429: rows in.
14. Cites: rows in. Ark: P585 proves tamed beasts that fight along; riding there is left out.
15. Picture 029: mended in `images/index.md`; 013 and 020 got truer captions too.

Small rows and small things: all in. One in other words: P680 says the ninth playthrough at most, not at least.

Found besides, by reading every cite of `01` to `10` again: the higher repair costs belong to 0.7 (February 2021), not to 0.8; two numbers with the wrong letter in `08` (N567, N630); motion sickness (P326 was never sick; nine others name it); achievements in custom games (7, not 9); pets (7 bad and 5 good reviews named); Minecraft isn't "half the price"; the story of July 2020 with N24, N25 and P42; month shares rounded properly in `00` and `03`; `12` now warns that Steam keeps the first date of a review that was changed later.

Not found, and marked so: number of BURG.L chips and Duper Discs, full lists of mutations and switches, Termite King, effects of the Fire Ant and Infected Broodmother suits, achievements in Creative and Playgrounds, keys for the map and V, composer.

`gm check`: form complete. `gm quotes`: 17 to look at, all of them titles marked "(title only)" or listed as such, and one address of the age board.
"""
open(r,'w',encoding='utf8').write(t)
