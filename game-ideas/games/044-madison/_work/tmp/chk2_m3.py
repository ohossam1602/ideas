import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
R={r['n']:r for r in (json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')) if r['n']}
mz=re.compile(r'maze|labyrinth|лабиринт|迷宫|迷宮|laberinto|labirinto|미로|labirent|labiryn|irrgarten',re.I)
for n in ['N425','N61','N256','N168','N257','N392','N398']:
    s=R[n]['text']
    for m in list(mz.finditer(s))[:2]:
        print(n,'|',s[max(0,m.start()-80):m.end()+80].replace('\n',' '))
