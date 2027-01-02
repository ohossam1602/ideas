import sys
B='/home/user/gmwork/games/046-bramble-the-mountain-king/'
rows=[
("09-what-players-disliked.md","One happy player lists it, too, as a part of the dark tale (P235, translated, Russian)."),
("09-what-players-disliked.md","N219, N302 (place not named), N339"),
("09-what-players-disliked.md","stick: while he hangs on cages"),
]
for f,o in rows:
    t=open(B+f,encoding='utf-8').read(); print(f,t.count(o),'|' in o)
