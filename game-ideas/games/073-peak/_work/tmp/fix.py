import glob
def f(n,pairs):
    p=glob.glob(n+'-*.md')[0]; s=open(p).read()
    for a,b in pairs:
        c=s.count(a)
        if c!=1: print(n,c,a[:70])
        s=s.replace(a,b)
    open(p,'w').write(s)
f('00',[('(P123, P733)','(P123, N733)')])
f('04',[('P733 praises','N733, a bad review, praises')])
f('07',[('| P733, P298, news 2025-11-13 |','| N733, P298, news 2025-11-13 |')])
f('08',[('is gone tomorrow (P394, P733)','is gone tomorrow (P123, N733)'),
 ('P978 climbs at night with own music (translated)','P978 read of a player who climbs alone at night with songs on, tried climbing alone and now does Ascent 8 that way (translated)')])
f('01',[('shows where you can stand (N49, P123)','shows where you can stand (N49)'),
 ('alone it is harder (N22)','alone the way to get it off is "kind of esoteric" (N22)'),
 ('while three ghosts watch and hold their breath (P659)','watched over by friends who are ghosts already (P659)'),
 ('| N7, N33, N938, P585 |','| N7, N33, N938 |'),
 ('swinging weights and arrow traps (N938; picture 003)','swinging weights and arrow traps with a warning beam (N938, news 2026-08-18; picture 003)'),
 ('P659, P394, N344, N1072 |','P659, P394, N344, N439, N894 |'),
 ('Lamp posts are meant to help, but P857 finds them useless | N843, N938, news 2026-08-18 |','Lamp posts are meant to help, but P857 finds them useless; N287 names one certain thing or a bell tower near you as the only help | N287, N843, N938, news 2026-08-18 |')])
f('02',[('P585, N356, N344, N1019','P585, N356, N344, N439, N1019'),
 ('Found by name: 9, plus the hidden Nadir and the top itself | P868, P887 |','Found by name: 9 (two each for levels 2 to 5, one for level 1), plus the hidden Nadir as the tenth; the top itself is a place of its own | P868, P887 |')])
