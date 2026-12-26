import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')]
v=re.compile(r'visage|visaje|визаж|비사지|ヴィサージュ|面容|面貌',re.I)
p=re.compile(r'(?<![A-Za-z0-9])(P\.T\.?|PT|p\.t\.?)(?![A-Za-z0-9])|(?i:silent ?hills|playable teaser)')
for k,n in (('P',992),('N',441)):
    S=[r for r in R if r.get('n','').startswith(k)]
    V={r['n'] for r in S if v.search(r['text'])}; T={r['n'] for r in S if p.search(r['text'])}
    print(k,'visage',len(V),'PT',len(T),'either',len(V|T),'of',n)
    if k=='P': print('PT-only sample', sorted(T-V,key=lambda x:int(x[1:]))[:40])
# two further claimed counts
def c(name,rx):
    x=re.compile(rx,re.I)
    for k in 'PN':
        S=[r['n'] for r in R if r.get('n','').startswith(k) and x.search(r['text'])]
        print(name,k,len(S))
c('clock',r'\bclock|часы|часами|часов[аоу]|reloj|rel[oó]gio|uhr(en)?\b|钟|鐘|時計|시계|zegar|horloge|orolog|saatler|годинник')
c('maze',r'\bmaze|labyrinth|laberinto|labirinto|лабиринт|迷宫|迷宮|미로|labirynt|labirent|labyrinthe|лабіринт')
c('clock-puzzle strict',r'clock ?(puzzle|part|room)|clocks\b|reloj(es)?\b.*puzzle|puzzle.*reloj|часами|钟表|時計|시계 ?퍼즐')
