exec(open('_work/tmp/rp_edit1.py',encoding='utf-8').read().split('# ---- 00')[0])
import sys; sys.path.insert(0,'_work/tmp')
from rp_tags import T
rep('02-content.md','| P148 (2021) | "2-3 hidden maps" and two new groups with the update of April 2021 |','| P148 (May 2020, added to later) | "2-3 hidden maps" and two new groups with a big update; that it is the one of April 2021 is a guess |')
rep('_work/keep.txt',"a bullet belt on the snow map | What players build with the given clothes: a modern army that the game itself does not have","a bullet belt on the snow map; two helmets carry a playing card, the ace of spades | What players build with the given clothes: a modern army that the game itself does not have. The card is not for ours: a clover leaf or a paper boat instead")
f='_work/notes.md'; rd(f)
L=''.join(f"- {k}: {len(v)}: {' '.join('N%d'%x for x in v)}\n" for k,v in T.items())
rep(f,"## Problems and blockers\n","""## Dec 30, first repair (after check 1)
- All 999 numbered bad reviews (N1 to N999) read whole a second time and put to points; lists in _work/tmp/rp_tags.py, word lists in rp_words.py, rp_cov.py tests that each word list finds every counted review and shows the uncounted hits. Table and word lists stand in 12. (The older mk12.py, w12.py and lists above are out of date.)
- New counts by reading:
"""+L+"""- 08-14: P155 P333 P398 P448 P456 P466 P600 P649 P665 P705 P932 P968 (70 hits read). 08-17: P41 P44 P51 P57 P82 P611 (12 hits read).
- N987 is insulted by the mocking achievement too (so 3, not 2).
- Mended: gaps 1 to 15 of checks/079-1.md and the small things; new sections in 02 (mods from outside, Hero Unit, hidden parts table, things of the alpha), 09-21, 11-20, 11-21.
- WebSearch in this repair: 0 (nothing outside could be opened).

## Problems and blockers
""")
rep(f,"Scores, team size, age rating and sales are \"not found\".","Scores, age rating and sales are \"not found\"; team size only as one player's belief (N404).")
rep(f,"- No full unit list: about 110 of 139 units named,","- What the Twitch link does, which objects open the Good and Evil maps, and in which campaigns own units are shut out: not found (reviews and news searched).\n- No full unit list: 110 of 139 units named,")
f='/home/claude/gmwork/checks/079-1.md'; s=rd(f)
F[f]=s.rstrip('\n')+"""

## Repaired

First repair, 30 December 2026. Every row of "Exact corrections" (26) was put in and tested against its review or news post; all 26 were right.

1. Own units in campaigns: 01 (rules of placing) now says both sides with dates (P668, P873, N888, P906, patch 1.0.7 against P402, P595); lesson also in 03, 08-2 and 11-4.
2. Which units are free: 03 corrected (row), 01 lists limited and open levels with their reviews (P70 and N511 added).
3. Good and Evil: 02 has a table of what P322, P817, P148, P799, N231, P578, P450 found, and the marked guess; 03 agrees. Which object opens them stays "not found".
4. Twitch (01, 02), Hero Unit (own section in 02, idea in 11-20), collector's edition (03) added.
5. Old versions that can still be had, and seven missing things of the alpha: 02.
6. Mods from outside: own table in 02, short in 07, 09-5 and 09-6.
7. Stars for all unproven groups in "Secret" and "Good and Evil"; also for Raptor, Raptor Rider, Ballooner, Mace Spinner, for which I found no proof either. "Sacred Elephant" is out. Each secret unit follows a group (P144) is told.
8. Samurai: both places corrected; only the shogun is named.
9. Clubber against clubber: corrected in 01, 02, 05; no campaign is named.
10. Counts: all 18 lists of 09 were made anew by reading all 999 numbered bad reviews whole once more. All were too low: 09-3 73 to 121, 09-5 61 to 90, 09-6 53 to 82, 09-7 51 to 78, 09-8 39 to 42 (and 9 to 13), 09-9 39 to 59, 09-10 40 to 63, 09-11 32 to 62, 09-12 24 to 47, 09-13 22 to 42, 09-14 22 to 30, 09-15 20 to 28, 09-16 14 to 15, 09-17 5 to 6, 09-18 23 to 25, 09-19 6 to 13, 09-20 9 to 10. Word lists, hits and numbers stand in 12. The lost secret units are named in 09-6 as a fault of their own.
11. Slow motion: 6 of 998. Search for secrets: N268 out, N517 and N554 in, so 6. Mocking achievement: three are insulted, not two (N987 as well). 08-14 now has a count too: 12.
12. P157's addition: told in 01, 07 and 09-11, with the note that nothing confirms it.
13. Phone edition: 07 and 00 (XD, 18 yuan, P968 against N781).
14. Possession that fails for half the units, how to switch on the BUG DLC, falling through the ground, licence agreement (09-21), patch limit and tangled code (09-12): all in.
15. Single statements: all put right by the rows; the hours are also corrected in 08 and 09.

Small things: all eight done (110 units named or described, so 29 missing, after the elephant left the list). Found besides: 01 said that no review names a difficulty, but P15 and P44 speak of "three different difficulties" (told now, meaning marked as a guess).

`gm check`: form complete. `gm quotes`: only the four search titles left.
"""
for k,v in F.items(): open(k,'w',encoding='utf-8').write(v)
