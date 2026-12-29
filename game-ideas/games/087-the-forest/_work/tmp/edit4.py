exec(open('/home/claude/gmwork/games/087-the-forest/_work/tmp/edit1.py',encoding='utf-8').read().split("ed('01-gameplay.md'")[0])
ed('01-gameplay.md',[
("nothing is lost, you walk out \"with all your stuff\" | P345, P254, P596, N679 |","nothing is lost, you walk out \"with all your stuff\" (N679) | P345, P254, P596 |"),
("To eat, drink or cook, the key is held, not tapped","To eat or drink, the key is held, not tapped"),
("see \"What is used up and what lasts\" | see there |","see the section on wear, after \"Fighting\" | N527, P326; the rest there |"),
("which is why several players call them the best food (P254, P674)","and they do not spoil in the pouch; three guides name them first among foods (P254, P596, P674)"),
("but players of all years report cannibals getting through or over (N367, N737, N950)","but players of 2018, 2023 and 2026 report cannibals getting through or over (N367, N737, N950)"),
("is therefore the safest base by common advice (P282, N301)","is therefore the safest base by the advice of P282 and N301, and of P674 for groups"),
])
ed('06-sound-and-music.md',[
("The long crash of a tree is the most satisfying sound of the game for many (P523, P773).","The tree that falls with a crash and breaks into logs is told as a high point by P523 and P773; how much of that is the sound is a guess."),
])
ed('09-what-players-disliked.md',[
("N970 calls the pictures and the task \"explore the wet cave\" useless as guidance.","N970 found nothing to go by but a task, \"explore the wet cave\", and \"a meaningless picture of a random tree with an X on it\"."),
])
ed('12-sources.md',[
("Shares by year (09-1,","SROW\nShares by year (09-1,"),
])
s=open(R+'12-sources.md',encoding='utf-8').read()
i=s.index("| L14 |"); j=s.index("\n",i)+1
s=s[:j]+"| S01 | no store for everything | negative | 18 of 1000 | 12 of 18, all read | chest, storage, cabinet, cupboard |\n"+s[j:]
s=s.replace("SROW\n","")
open(R+'12-sources.md','w',encoding='utf-8',newline='\n').write(s)
n=open(R+'_work/notes.md',encoding='utf-8').read()
n=n.replace("gamepad and PS4 buttons, crouch key, composer (only a guess), press texts.","gamepad and PS4 buttons, composer (only a guess), press texts; since the first repair also: length of the waiting time between two sleeps, time a plant needs, how much most stores hold, parts of the incendiary spear.")
n+="""
## First repair (2026-12-29)
- Report checks/087-1.md: all 14 gaps and the small things mended, 37 rows put in with fixes.py after testing, three of them then reworded (skin rack against N560; keycard clue; garden rules moved from 01 to 02).
- New: 01 "The plain rules in one table", "What is used up and what lasts", sleep rules, joining; 02 "Storing", "Gardens and cages"; 03 fixed limits; 07 keys C (save), Esc, F, Z, X.
- Searched in all languages (script tmp/rp.py: regex over whole reviews; posts by awk): sleep, wear and repair, gardens, storage, food, difficulty, death, co-op, keys, keycard, worm, carrying limits.
- No WebSearch used (the questions are not answered by titles). Tools: tmp/edit1.py to edit4.py hold the replacements.
"""
open(R+'_work/notes.md','w',encoding='utf-8',newline='\n').write(n)
rep=R+'../../checks/087-1.md'
r=open(rep,encoding='utf-8').read().rstrip()+"""

## Repaired

First repair, 29 December 2026. Every row and gap was tested against its source; the 37 rows were put in with `fixes.py`, three were then reworded.

1. Speech: mended in 00, 05, 06, 07 (news 2017-03-27 and 2017-11-18 read; P216, P436, P742).
2. Sleep: five rules written into 01, "Time": safe, not always allowed, fixed length, hardly needed, all together. Added from the reviews: waiting time is not shown (N837), one reckons a day and a half (N933), sleepers were attacked in early versions (P37, P119).
3. Wear: new section in 01, "What is used up and what lasts", with mending; also drawn upon in 03.
4. Gardens: new section in 02, "Gardens and cages"; 01 points to it.
5. No chest: new section in 02, "Storing", with a table of stores; counted anew (18 of 1,000 hold a word, all read, 12 mean it; list S01 in 12); also in 03, 09-3 and 11-1. One word of the gap was wrong: lizard skins (N560) can be stored, the makers built a skin rack (news, 2016-08-04).
6. Difficulty: fixed after the start (P722, N686), but the console changes it (P493); the boss in peaceful mode; N965 and P456 differ on enemies in the caves, both given.
7. Fires: in 02, "Buildings", and 01.
8. Passengers: at least 43; 14 awards without name, in 02 and 12.
9. Crouch: Ctrl (N508) in 07 and 12.
10. Worm: P477 marked as a guess, P627 and P628 added in 01 and 12.
11. Start place: random; two later witnesses added (P630 of 2022, N955 of 2026).
12. Numbers and citations: all five mended (history recomputed from the tsv). Of the same kind, also mended: 06 ("most satisfying sound for many") and three broad claims in 01.
13. Smaller content: spear, modern arrows (better source: news, 2017-12-15), outfits, times of day, date of the second ending: all in.
14. Keycard clue: moved to the laboratory door in 01, 02 and 09-6. "The only clue" was not taken over: N883 had met another hint before.

Small things: all mended (sheets of paper in 04, `images/index.md` and `keep.txt`; day 1; slow healing; N892; "One years later"; ten pieces each; machete and club; Cave 6).

Point 2b of LOCAL.md: each question is now answered in 01, "The plain rules in one table", or called "not found" in 12. New keys in 07: C (save), Esc, F, Z (guess), X.
"""
open(rep,'w',encoding='utf-8',newline='\n').write(r)
