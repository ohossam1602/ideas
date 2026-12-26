import json,re,sys
R=[json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')]
U=[r for r in R if r['n']]
def split(l): return (sum(1 for n in l if n[0]=='P'), sum(1 for n in l if n[0]=='N'))
print('lines',len(R),'numbered',len(U), 'P/N', split([r['n'] for r in U]), 'kinds', sum(1 for r in R if r['kind']=='positive'), sum(1 for r in R if r['kind']=='negative'))
def cnt(f):
    return [r['n'] for r in U if f(r['text'])]
S=lambda rx,fl=re.I: (lambda t: bool(re.search(rx,t,fl)))
pt=lambda t: bool(re.search(r'visage|visaje|визаж|비사지|ヴィサージュ|面容',t,re.I) or re.search(r'(?<![A-Za-z0-9])(P\.T\.?|PT|p\.t\.)(?![A-Za-z0-9])',t) or re.search(r'silent ?hills|playable teaser',t,re.I))
print('PT/Visage', split(cnt(pt)))
print('BlueKnees', split(cnt(S(r'blue[ -]?knee|blue ?kn[ea]|син\w* ?колен|колен\w* син|蓝膝|藍膝|파란 ?무릎|青い?膝|rodillas? azul|joelho azul|genou bleu|niebiesk\w* kolan|blau\w* knie'))))
print('mazes', split(cnt(S(r'maze|labyrinth|лабиринт|迷宫|迷宮|laberinto|labirinto|미로|labirent|labiryn|irrgarten'))))
print('clocks', split(cnt(S(r'\bclocks?\b|\bчас(ы|ов|ами|ах)\b|时钟|時鐘|钟表|reloj|relógio|시계|\buhr(en)?\b|\bsaat\b|zegar|horloge'))))
print('friends/stream', split(cnt(S(r'friend|друз|朋友|amig|\bfreund|친구|arkada|znajom|przyjac|\bamis?\b|stream|стрим|直播'))))
print('argentina', split(cnt(S(r'argentin|аргентин|阿根廷|아르헨'))))
print('refunded', split([r['n'] for r in U if r.get('refunded')]))
