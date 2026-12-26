import io,re,sys
base='D:/Omar Games/games/019-aquarist/'
def mend(f,pairs):
    p=base+f; s=io.open(p,encoding='utf-8').read()
    for old,new in pairs:
        c=s.count(old)
        if c!=1: print('!!',f,c,old[:70]); continue
        s=s.replace(old,new)
    io.open(p,'w',encoding='utf-8',newline='\n').write(s)
for f in ('08-what-players-liked.md','09-what-players-disliked.md'):
    p=base+f; s=io.open(p,encoding='utf-8').read()
    n=len(re.findall(r'\btr\.',s))
    s=re.sub(r'\btr\.(?=[,)])','translated',s)
    io.open(p,'w',encoding='utf-8',newline='\n').write(s); print(f,'tr. replaced:',n)
mend('00-overview.md',[
 ('makes "medium and low-budget" games about hobbies','makes "medium and low-budget" (translated) games about hobbies'),
 ('("Simulation, Sandbox, Management, Relaxing")','(Simulation, Sandbox, Management, Relaxing)')])
mend('03-progression-and-economy.md',[('"Needs the DLC to be worth it" (P796)','"It does need the DLC to be worth it" (P796)')])
mend('06-sound-and-music.md',[('"adapts to the circumstances of the game", says one reviewer','"adapts to the circumstances of the game" (translated), says one reviewer')])
mend('07-controls-and-interface.md',[
 ('plus "back to this morning" |','plus *back to this morning* |'),
 ('a preview "will this fish be happy in tank 2?" |','a preview *will this fish be happy in tank 2?* |'),
 ('| Photo without interface | F12 | LB and RB together (November 2026) | |','| Screenshot for the picture frames | F12 (May 2024) | LB and RB together (November 2026) | not found |'),
 ('| Torch | F | right stick | right stick |','| Torch | F | right stick | right stick |\n| Switch prompts seen | | | A grabs, X inspects, the direction pad sells (`008`) |'),
])
mend('08-what-players-liked.md',[
 ('Show in the game "asked for by players".','Show in the game which things players asked for.'),
 ('### 10. "Just one more tank"','### 10. Just one more tank')])
mend('09-what-players-disliked.md',[('("start this job again")','(*start this job again*)')])
mend('10-similar-games.md',[('a short brief with a face ("a calm corner for a dentist")','a short brief with a face (for example: a calm corner for a dentist)')])
mend('11-how-ours-could-be-better.md',[
 ('"Start this job again" and "go home" stand in each menu','*Start this job again* and *go home* stand in each menu'),
 ('"Would it be happy in tank 2?" The shop card replies yes, no, or "yes, with two more plants", for each tank you own.','*Would it be happy in tank 2?* The shop card replies yes, no, or *yes, with two more plants*, for each tank you own.')])
mend('12-sources.md',[('"(patch note, month year)" = news list','`(patch note, month year)` = news list')])
