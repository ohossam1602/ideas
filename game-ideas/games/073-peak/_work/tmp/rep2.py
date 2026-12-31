import glob,re
B='/home/claude/gmwork/games/073-peak/'
def f(n,pairs):
    p=glob.glob(B+n)[0]; s=open(p).read()
    for a,b in pairs:
        c=s.count(a)
        if c!=1: print('!!',n,c,a[:90]); continue
        s=s.replace(a,b)
    open(p,'w').write(s)
f('09-*.md',[('About 38. More than half of them simply find it dull without friends (own estimate from the reading); the rest name'.replace('About','about'),'about 38. 22 of them find it dull or not worth it without friends; the rest name')])
f('00-*.md',[
('Nintendo Switch 2, with play across all of them and Steam |','Nintendo Switch 2, with play across all of them and Steam. Badges and progress do not move from Steam to a console, and mods do not work together with console players |'),
('| Time to everything | About 40 hours (P478), 70 hours (P913), 99.9 hours (P884) |','| Time to everything | Before the last update 35 hours (P164, September 2025) and about 40 (P478, March 2026); after it 70 (P913) and 99.9 (P884) |'),
])
f('03-*.md',[
('About 40 hours (P478, before the last update), 70 (P913)','35 hours (P164, September 2025) and about 40 (P478, March 2026), both before the last update with its 10 more badges; 70 (P913)'),
('| Partners |','| Moving to a console | Progress does not come along; badges must be earned again (news 2026-10-22) | news |\n| Partners |'),
])
f('05-*.md',[
('- Statues','- Statues') if False else ('| **The lost troop** | Only statues and amulets | Regret (guess) |','| **The lost troop** | Statues with amulets. P849 loved seeing "the souls of several explorers" in the last update, and P864 names an "island of ghosts" (translated); whether these are the lost scouts is a guess | Regret (guess) |'),
('How exactly was not found in any review; N886 calls it the "bing bong ending" and carried Bing Bong as well, so the toy is probably needed, too (guess).','How exactly was not found in any review; N886 calls it the "bing bong ending" and lost Bing Bong together with the amulets, so the toy is probably needed, too (guess).'),
('4. He became a vengeful being that throws everyone off the mountain who leaves the others behind (P174, P903).','4. He became a vengeful being that throws everyone off the mountain who leaves the others behind (P174, P903), by two players from a distance of about 300 metres (P1026, N300).'),
])
f('07-*.md',[
('| Jump; also grabs a wall in the air | name of the key not found | news 2025-09-25 |','| Jump; also grabs a wall in the air | space bar (as N1047 used it) | N1047, news 2025-09-25 |'),
('| Pause menu | name of the key not found | |','| Pause menu | Esc | N588, P952 |'),
('| Crouch, point at something, emote wheel, talk | names of the keys not found |','| Crouch, point at something, emote wheel, talk | names of the keys not found (all reviews searched for key names, news, pictures) |'),
('| Give up when fainted |','| Look up all keys | page "controls" in the pause menu since 17 June 2025, called "Rebind Controls" since 23 September 2025 | news |\n| Give up when fainted |'),
('N628 finds the layout "not made for humans" (translated).','N628 finds the layout "not made for humans" and hates most that you sprint by pressing the stick (translated).\n- Push to talk is on the Select button (news 2025-07-04).'),
('| Above the bar | Short messages such as "Morale boost!! x4 scouts" | 012 |','| Above the bar | Short messages such as "Morale boost!! x4 scouts" | 012; pictures 011 and 012 carry the words "Development Build", so texts may differ in the finished game |'),
])
f('images/index.md',[
('stands above the second, yellow bar |','stands above the second, light green bar; "Development Build" at the lower right, so texts may differ in the finished game |'),
('bar with weight, hunger, injury and curse |','bar with weight, hunger, injury and curse; "Development Build" at the lower right |'),
])
f('_work/keep.txt',[
('stands above the second, yellow bar |','stands above the second, light green bar; "Development Build" at the lower right, so texts may differ in the finished game |'),
('phone, first-aid kit and guide in the pockets, "Newling" top right','lantern, first-aid kit and a box of "Thick Mints" biscuits in the pockets, "Neuling" (German, the easiest step) top right'),
])
wl=open(B+'_work/tmp/wl2.md').read()
hand='''### Counted by hand from the hits

Counted twice: on 30 December 2026 with the lists above and partly from notes, on 31 December 2026 again with the wider lists below. The first counts were too low for most points. The review numbers behind the second count stand in `_work/notes.md`.

| Point in 09 | Hits read (wider list) | Fitting | First count |
|---|---|---|---|
| 5 choice of the map | 31 | about 18 | not counted |
| 6 hunger and loot | 103 | about 44 | about 40 |
| 8 watching while dead | 86 and 14, plus N345 found while reading | about 22 | about 17 |
| 9 climbing feel and fall damage | 104 and 56 | about 57 | about 42 |
| 10 hurt and useless | 34, plus some found while reading other lists | about 24 | not counted |
| 14 Alpine | 53 | about 22 | not counted |
| 15 no strangers | 56 | about 22 | about 21 |
| 16 bad alone | 95, plus some found while reading other lists | about 38 | about 22 |
| 17 Gloom | 31 | about 16, of them 12 on frogs or the ghost | about 20 (wrong: it held crashes, chains and condors) |
| 18 fog; waiting for weather | 44; 16 | about 18; 10 | about 17 |
| 19 nothing explained | 55 | about 29 | about 18 |
| 20 hat; contract | 35; 15 | 19; 14 | 19; 14 |
| 21 size | 17, plus N1079 | 13 | 12 |
| 22 motion sickness | 15 bad, 22 good | about 6 bad, 9 good | about 6 and 11 |
| no pause | 14 | 10 | 10 |
| condors | 7 bad, 6 good | 6 bad; P980 as a complaint | not counted |
| limit of four | 13 bad, 28 good | 4 bad; 5 good ask for more or point to a mod | not counted |
| the Scoutmaster | 11, plus N143, N235 and N550, who call him a skeleton monster | at least 5 | not counted |
| 08, point 17: ghosts of friends | 36 good | 16 | 9 of 14 read |

### Wider lists of the second count

Exact search patterns: `_work/word-lists-repair.tsv`. Read as above; brackets hold forms of one word.

| Subject | In bad reviews | In good reviews | Words |
|---|---|---|---|
'''+wl
p=glob.glob(B+'12-*.md')[0]; s=open(p).read()
s,n=re.subn(r'### Counted by hand from the hits\n.*?(?=\n## Rights)',lambda m:hand,s,flags=re.S); print('hand',n)
a='For small lists every hit was read. For large ones about 24'
print(s.count(a)); s=s.replace(a,'For small lists every hit was read, a second time with wider lists on 31 December 2026. For large ones about 24')
open(p,'w').write(s)
