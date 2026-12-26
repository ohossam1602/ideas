import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')]
rx=re.compile(r'maze|labyrinth|лабиринт|迷宫|迷宮|laberinto|labirinto|미로|labirent|labiryn|irrgarten|\bclocks?\b|\bчас(ы|ов|ами|ах)\b|时钟|時鐘|钟表|reloj|relógio|시계|\buhr(en)?\b|\bsaat\b|zegar|horloge',re.I)
for r in R:
    if r['n'].startswith('N'):
        t=r['text']; m=rx.search(t)
        if m: print(r['n'], t[max(0,m.start()-90):m.end()+110].replace('\n',' '))
