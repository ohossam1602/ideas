import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
R={r['n']:r for r in (json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')) if r['n']}
mz=re.compile(r'maze|labyrinth|лабиринт|迷宫|迷宮|laberinto|labirinto|미로|labirent|labiryn|irrgarten|лабірин',re.I)
ck=re.compile(r'\bclocks?\b|с часами|часами|часов(?:ой|ую|ая) (?:загадк|головолом|комнат)|комнат[аеуы] (?:с )?часами|时钟|時鐘|钟表|修钟|找钟|reloj|relógio|시계|\buhr(en)?(puzzle|rätsel)|saat bulmaca|zegar|horloge',re.I)
for name,rx in (('maze',mz),('clock',ck)):
    for k in 'PN':
        hit=[n for n,r in R.items() if n.startswith(k) and rx.search(r['text'])]
        print(name,k,len(hit),' '.join(hit))
t=open('D:/Omar Games/games/044-madison/_work/reviews/positive-02.txt',encoding='utf-8').read()
ns=list(dict.fromkeys(re.findall(r'(?m)^\W*(P[0-9]+)\b',t)))
print('portion2 maze or clock or church', [n for n in ns if n in R and (mz.search(R[n]['text']) or ck.search(R[n]['text']) or re.search(r'church|церк|教堂|igreja|iglesia|교회',R[n]['text'],re.I))])
