import json,re
D={}
for l in open('/home/claude/gmwork/games/099-the-witness/_work/reviews/raw.jsonl'):
    d=json.loads(l);D[d['n']]=d
Q=[('talos|塔罗斯|塔洛斯','N432 N614 N498 N235 P957 P455'),('braid|时空幻境','N12 N311 N63 P418'),('myst|riven|神秘岛','P957 N74 P652 P140'),('portal|传送门','N55 P455 P550'),('sudoku|puzzle book|crossword','N413 N187 N68 N76'),('looker','N644 N766 N588 N691 N838'),('outer wilds|星际拓荒','N978 N503 P862'),('antichamber|anti-chamber','P184 N79'),('the room','N256'),('fez','P117 N233 N242'),('turing','N170 P455'),('quern','P652 N217')]
for p,ns in Q:
  print('\n#####',p)
  for n in ns.split():
    t=re.sub(r'\s+',' ',D[n]['text']);last=-1
    ms=list(re.finditer(p,t,re.I))
    if not ms: print(n,'NO HIT');continue
    print(n,end=': ')
    for m in ms[:3]:
        a,b=max(0,m.start()-230,last),min(len(t),m.end()+260)
        if b>a: print('> '+t[a:b],end=' ')
        last=b
    print()
