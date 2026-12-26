import json,re,sys
R=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
clock=re.compile(r'clock|час(ы|ов|ам|ах|ами)\b|часик|时钟|钟表|钟|鐘|시계|\bUhr(en)?\b|reloj|horloge|rel[oó]gio|zegar|saat bulmaca|годинник|時計|orolog',re.I)
maze=re.compile(r'maze|labyrinth|лабиринт|лабірінт|迷宫|迷宮|迷路|미로|laberint|labyrinthe|labiryn|labirint|labirent|labirinto',re.I)
for lab,S in (('negative',[r for r in R if r.get('n','').startswith('N')]),('positive',[r for r in R if r.get('n','').startswith('P')])):
    c=[r['n'] for r in S if clock.search(r['text'])]; m=[r['n'] for r in S if maze.search(r['text'])]
    print(lab,len(S),'clock',len(c),'maze',len(m))
