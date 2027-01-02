import sys; sys.path.insert(0,'/home/user/gmwork/games/046-bramble-the-mountain-king/_work/tmp')
from edit046 import edit
edit('06-sound-and-music.md',[('| Hedgehog ride, end |','| Hedgehog ride, and once more in a late part (see below) |')])
B='/home/user/gmwork/games/046-bramble-the-mountain-king/_work/notes.md'
open(B,'a',encoding='utf-8',newline='\n').write('''
## FIRST REPAIR, 2 January 2027 (from checks/046-1.md)
- All 8 gaps and the small rows mended; what was done stands in the report under "Repaired".
- New evidence found in the saved reviews: time marks for the chapter lengths (P172: 99 min to the end of chapter 6; N418: under 0.9 h past the butcher; N219: 3 h and N386: 70% at the tower; N79: whole game 3.5 h); P321 hears the best song twice, at the beginning and end; P756 (Russian) counts the swamp as chapter 9 and Skogsra's Grove as 11, names the moose at Tuva's lake, the mylings and the old tale of Tuvstarr; P238/N29/N355: Tuva calls Olle to account after the Skogsra; N227/N370/N383 could not get back to the brightness setting, SVG/N412 could; N35/P17/P515: quitting costs ground; P132: films can be skipped; P214: a nod to The Witcher.
- The checker was wrong in one small row: that the hymn is sung in Sweden AND Finland at the end of the school year stands in the Steam news of 24 April 2023.
- Helper scripts of this repair: _work/tmp/edit046.py, fix_a.py to fix_k.py, ctx046.py, stop046.py, long_quotes.py.

## Problems and blockers
- No website could be opened in this repair (the computer refuses all of them), so nothing new was fetched. Two web searches gave titles and addresses only.
- Not provable with the saved material: when and where the music was written (VGMdb album page 129209 seen only as a search result), the scene of the second hymn, US prices of the art book, soundtrack and Deluxe bundle (saved pages show a cheaper price region), names and number of chapters 7 to 9 (PowerPyx 17 chapters, P756 one fewer), tales in storybooks 5 and 6, pictures of menus, pad buttons for jump and action, the five "Easter eggs" of the makers' video.
- Chapter lengths stay guesses; they are now one consistent guess in 00, 01, 02 and 03.
''')
R='/home/user/gmwork/checks/046-1.md'
s=open(R,encoding='utf-8').read(); assert '## Repaired' not in s
s=s.rstrip('\n')+'''

## Repaired

First repair, 2 January 2027. No website could be opened; everything was looked up in the saved pages, the Steam news and the reviews.

1. **Drop-off:** mended in 03 (text, table, reading), 09 ("Why people stop playing") and 02 ("What the shares tell a designer"): "Bait" is only a lower limit; at most 33.5% stopped before the cage, at least about 9 of 100 between it and chapter 10, no figure for the first 90 minutes.
2. **Chapter length:** one guess in 00, 01, 02 and 03, now fitted to five time marks from reviews and press (40 minutes to the kidnapping, 99 minutes to the end of chapter 6, 3 hours or 70% at the tower); chapter 3 is "large", chapter 4 has its row in 03, the minutes add up to 270 and the shares to 100%.
3. **Black film:** one fault in 09 (the lighthouse of the patch notes is the tower), marked as not cured, with GE-Proton and the failed Proton versions of N386; the same in 00, 03, 04 and 07. Three more faults from the reviews added to the table (N35, N382, P640).
4. **Cited reviews:** 07 "Saving" rewritten (P515, N35, P17); 03 start of the game with ten reviews read again, only two of them give a time; 06 "Silence" says what P327, P726, P859 and N375 really write.
5. **Violet:** rule in 04 corrected after looking at 034, 056, 061, 088, 098 and 099; the hint for artists says that Bramble breaks the rule.
6. **Water:** 01 has a table of what water does and where; 05 no longer says "swims"; 09-7 names N23 and N282 as players' words.
7. **Naecken:** 05 tells the tale after the news of 5 October 2021 (into the woods) and gives the lake to the post of 11 June 2022.
8. **Music:** (a) the line on place and time of writing is marked as seen only in a web search (VGMdb album 129209, page not opened) and unproven; (b) the second hymn now rests on P321 and the reprise on the album; the scene is declared as not known.

**Small things:** all done (two quotes cut to two sentences, climbing, Steam Deck frames, captions 020, 071 and 092, step 16, rows for toad king, shadow children and Prince Ulrik). Not changed: the hymn in Finland was right, its source is the Steam news of 24 April 2023 (now named). US prices of the extras stay open: the saved pages show only the cheaper region; 12 says so.

**Also searched** (every "guess" and "not found"): added from the reviews are the moose, the mylings and the tale behind Tuva (P756), Tuva's reproach (P238), brightness (five reviews disagree), skipping films (P132), rowing keys (N375, uncertain), a second count of the chapters (P756).
'''
open(R,'w',encoding='utf-8',newline='\n').write(s)
