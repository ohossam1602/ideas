G='/home/claude/run/game-ideas/games/090-the-long-dark/'
def rep(f,prs):
    s=open(G+f).read()
    for a,b in prs:
        n=s.count(a)
        if n!=1: print('!!',f,n,a[:70]); continue
        s=s.replace(a,b)
    open(G+f,'w').write(s)
import json
c=json.load(open(G+'_work/cand.json')); print('cand',len(c))
rep('images/index.md',[("21 from the Steam store","23 from the Steam store"),("Twelve candidates were left out","Ten candidates were left out")])
rep('08-what-players-liked.md',[("What players praise and critics hardly name comes only with the hours: the calm (14), the long play (12) and the tales of a run (7). A review written after a week can't know them.","The long play (12), the calm (14) and the tales of a run (7), which players praise, hardly appear in the passages we read from critics. Calm and long play grow with the hours (table above), which a review written after a week doesn't have (guess).")])
rep('09-what-players-disliked.md',[("since they concern what came after: the years of waiting (1), the add-ons (5), the sequel (16) and the forum (4)","since most of them concern what came after: the years between the episodes (1), the add-ons (5), the sequel (16) and the forum (4)")])
rep('01-gameplay.md',[("| bright fire, torch or flare held up (it circles and comes back),","| torch or flare held up (it circles and comes back), a fire only in part since 2019 (below),")])
rep('11-how-ours-could-be-better.md',[
("17 disappointed reviews blame the lack of support for mods (09, smaller).","17 disappointed reviews blame broken mods or the missing support for them (09, smaller)."),
("- **Same winter on both:** save by a code or the store's own cloud, so that one plays house days on the phone and journeys at the desk.",
"- **Same winter on both:** valley, rules and saves are one and the same, only the view differs. Save by a code or the store's own cloud, so that one plays house days on the phone and journeys at the desk. If there is money for one view only, take the painted side view: it runs on the PC too."),
("## The first hour, to show how it fits","""### 31. Kinds of winter, not grades of courage
Four winters by name, each a different game and none called easy or hard: the **quiet winter** (no beast ever comes near, nobody dies; weather, work, neighbours), the **lean winter** (little food, much sharing), the **hard winter** (black frost early, all guests come), the **lonely winter** (all other houses dark but one). Every single rule can be changed, the set becomes a code of eight letters, and diary, feats and epilogue count in all of them. (answers 09-15, 09, smaller: achievements; keeps 08-19, 08-14)

### 32. Five short tasks for one evening
Beside the long winter stand five closed ones of one to two hours, each with one aim and a clear end: bring the doctor's bag over the pass before dark on the second day; keep one stove burning for ten days with nothing but what is in the house; cross the river nine times in a false spring. They use the same valley and teach one craft each. (answers 09-8, keeps 08-25)

### 33. The diary writes itself
Each evening one line is made out of what happened, in the voice of the ferry keeper: *Day 23. Two ridges, one mitten lost. The weaver's lamp was burning.* At the end stands a booklet of 60 to 120 lines with ten small pictures, which one can read, print and show. It is made from about 300 building blocks; the oddest event of the day is chosen, not the largest. (answers 09-6, 09-2, keeps 08-7)

## The first hour, to show how it fits"""),
])
rep('_work/handover.md',[]) 
