def ed(f,pairs,n=1):
    t=open(f,encoding='utf-8').read()
    for a,b in pairs:
        c=t.count(a)
        if c!=n: print('!!',f,c,a[:80]); continue
        t=t.replace(a,b)
    open(f,'w',encoding='utf-8').write(t); print(f,'ok')
ed('11-how-ours-could-be-better.md',[
("(Octodad has at most a button for lying down, which one guide names and the game hardly seems to teach; see `07`, section 2.)",
 "(For Octodad one guide names a button for lying down flat; see `07`, section 2.)"),
])
a1="All chores of the level can be seen from here."; b1="Part of the garden is in view too (tree with birdhouse, seesaw, water slide); the flower bed and the shed are not."
a2="stairs for adults and a tunnel for kids, and Octodad takes the wrong one."; b2="stairs for adults and a tunnel for kids, and Octodad may take the wrong one (TV Tropes)."
for f in ('images/index.md','_work/keep.txt'): ed(f,[(a1,b1),(a2,b2)])
ed('12-sources.md',[
("| the six ties of the two Shorts, how to get Domino Dynamo, wearing ties |",
 "| the six ties of the two Shorts, how to get Domino Dynamo and Cod of Duty, wearing ties, the Coral Tie that exists only in the story, the Pi Tie, the B button for lying down |"),
("| Players with a gamepad | 40% of PC players",
 "| Third tie in Silent but Dadly | White Tie in the ladies' room (Gamer Walkthroughs), Pi Tie in the gift shop (Steam guide of Dec 2024) | both named |\n| When Free Play opens | after the story (Cheat Code Central, two reviews), each level after it is completed (PS4 Trophies Gaming) | both named |\n| Name of the middle step of difficulty | Medium (review P438), normal (Kotaku, review P674) | both named |\n| Players with a gamepad | 40% of PC players"),
("## 9. How sure we are\n",
 """## 9. Repair of 2 January 2027

The manual was mended after a check. No new page could be opened (the network of the computer used refuses all outside sites); everything added comes from the saved pages, the patch notes, the pictures and the 1,575 saved reviews. Numbers such as N22 or P438 in the text are the numbers of single reviews in our collection (N = not recommended, P = recommended).

Seen only as search result, page not opened (nothing in the manual rests on them; they may settle what is still open):

- a list of ties at https://strategywiki.org/wiki/Octodad:_Dadliest_Catch/Ties (title only): White Tie or Pi Tie
- a walkthrough with general hints at https://www.trueachievements.com/game/Octodad-Dadliest-Catch/walkthrough/2 (title only): steps of difficulty
- "Easy Number 1 Dad Achievement or Trophy Guide" at https://www.chaptercheats.com/cheat/pc/123689/octodad-dadliest-catch/hint/126080 (title only)
- a review at https://www.gamezebo.com/reviews/octodad-dadliest-catch-review/ (title only)
- a page on unused content at https://new.tcrf.net/Octodad:_Dadliest_Catch (title only)

## 10. How sure we are
"""),
])
t=open('_work/notes.md',encoding='utf-8').read()
t=t.rstrip('\n')+"""

## Repair after check 1 (2027-01-02)

Done: gaps 1 to 5 of checks/061-1.md, the reason in 08 point 20, all small things. Every cited review was read again (raw.jsonl).
New facts found while looking: three steps of difficulty (P438, N188, P674); four ties only in the story; B = lie down flat (Steam guide 3391390233); "Auto Mode Switch" setting (patch 25 Apr 2014); model preview in the options (P337); hand pain 4 N + 3 P (N217 was missed before); the one-button swim: N37, N152, P238, P289, neutral P862, Stevivor, makers' own verdict in post-mortem 3.
Mistakes also mended elsewhere: a two-player split by sides or by choice exists (P471, P514, P66, P622, P698), although P674 asks for it; "many of them with a mouse" was unfounded (5 of 141 name mouse or track pad).

## Problems and blockers

- No outside page can be opened from this computer (network refuses). Left open because of that: exact menu names of the difficulty steps; White Tie or Pi Tie as third tie of Silent but Dadly; how many balls Dolphin Dunks needs; where the machines Cayman Jaw Claw, Fruit Blaster and Drip Dropper stand; whether the swimmer can be steered with the stick; which menu opens the tie list, the Stats and the limb choice; whether the Apple TV remote works; exact order of tasks in the two Shorts.
- The web search gives titles only. StrategyWiki has a page "Ties" and TrueAchievements a walkthrough that may answer the first two, but both sites refused the tool on 2026-12-25.
- The Steam guide and the walkthrough disagree on one tie; both are named in 02.
"""
open('_work/notes.md','w',encoding='utf-8').write(t+"\n" if not t.endswith("\n") else t)
