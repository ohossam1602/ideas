import json,sys,io,re
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
pat=re.compile(r'online|deliver|motor|rider|address|house|town|city|open.?world|доставк|город|мир|外卖|地图|开放|배달|配達|livr|Liefer|entreg|dostaw|kurye|teslim|monde ouvert|mundo abierto|mundo aberto',re.I)
for l in open('D:/Omar Games/games/007-fast-food-simulator/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r['date']>='2026-11-21':
        t=' '.join(r['text'].split()); m=pat.search(t)
        if m and r['n'] not in ('N1015','N1031','P965'):
            a=max(0,m.start()-80); print(r['n'],r['date'],r['language'],':',t[a:a+260])
