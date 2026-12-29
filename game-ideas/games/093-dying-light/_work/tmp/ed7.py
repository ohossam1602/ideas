B='/home/claude/gmwork/games/093-dying-light/'
def r(f,o,n):
    s=open(f,encoding='utf-8').read(); assert s.count(o)==1,(f,o,s.count(o)); open(f,'w',encoding='utf-8',newline='\n').write(s.replace(o,n))
r(B+'09-what-players-disliked.md',"(the patterns in 12 alone find 10 and 9); about two thirds of them complaints (estimate).","(the patterns in 12 alone find 10 and 9). Read one by one, 9 of the 11 and 9 of the 12 are complaints.")
r(B+'_work/notes.md',"\n## Problems and blockers","""
### Second repair (2026-12-29)
All 9 gaps of checks/093-2.md and its small things mended; every source read again first. No web search. New facts: keys for hook (N461), medkit (P466), aiming the bow (P274); order of keys in the last fight (P694); Crane becomes the Night Hunter (P545, P245), while P900, P670, P1011 say Volatile. Hellraid 11 hits (N946 writes it with one l), 9 complaints; Bozak 12 hits, 9 complaints. Scripts: _work/tmp/ed6.py, ed7.py.

## Problems and blockers""")
R='/home/claude/gmwork/checks/093-2.md'
s=open(R,encoding='utf-8').read().rstrip('\n'); assert '## Repaired' not in s
s+="""

## Repaired
Second repair, 29 December 2026. Every source was read again before a change; no web search.
1. Keys: rows for hook, medkit and bow added in 07; the last fight now has the order of P694 in 07 and 01, with N139 and N436 beside it.
2. End of The Following: the Night Hunter (P545, P245, P734) stands in 05, item 19, and in 01, section 6; added that P900, P670 and P1011 speak only of a Volatile. Rais' only dose and Crane's reasons for keeping the file are in 05, items 11 and 14.
3. Versus play: the two sentences on mine and boosters in 01, section 10, now follow the post. The sentence on removed items beside them too: Last Wish is named by N527 only, not by N639.
4. Shields: 02 now names N527 and N612 as the source and says what the post says.
5. Spike: both posts of January 2022 given in 05.
6. Rais on the roof: 01 now gives the three different reports; "One slip and it starts anew" in 09, point 4, was the same mistake and is mended.
7. Radio tower: "Antenna district" in 01 and 02.
8. "Night hunter" for the Volatile: mended in 04, images/index.md and _work/keep.txt.
9. Hellraid: 11 hits in 09 and beside the pattern in 12. All 23 hits on Hellraid and Bozak were read: 18 are complaints, so the estimate "two thirds" gave way to the count.
Small things: all six mended (12 pattern; dam in one row; Jafar; three endings heard, two seen; Jasmine, seen in picture 026; real night only after the air drop mission). The Bozak time by number of players (P75) is in 02.
"""
open(R,'w',encoding='utf-8',newline='\n').write(s)
