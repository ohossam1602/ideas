import json,re,sys,collections
R=[json.loads(l) for l in open('raw.jsonl',encoding='utf-8')]
P=[r for r in R if r['kind']=='positive' and r.get('text')]
N=[r for r in R if r['kind']=='negative' and r.get('text')]
print('pos',len(P),'neg',len(N))
def cnt(S,pat):
    rx=re.compile(pat,re.I)
    hit=[r for r in S if rx.search(r['text'])]
    return hit
aged=r"(aged (very |really |so |extremely |pretty |quite |super )?(well|good|great|amazing|beautiful|perfect|fine|nicely)|holds up|still holds|stood the test|stands the test|hasn'?t aged|timeless|still (scary|good|great|amazing|the best|terrifying|looks)|even today|to this day|even (in|after) (20|1[0-9])|years later|до сих пор|по сей день|выдержал|не устарел|актуален|hala (cok|çok)|günümüz|envelhec|envejec|bien vieilli|gut gealtert|今でも|至今|现在(玩|看)|不过时|經典|过时)"
h=cnt(P,aged)
years=collections.Counter(r['date'][:4] for r in h)
print('aged-pos',len(h),sorted(years.items()))
dated=r"(dated|outdated|aged (badly|poorly|terribly)|hasn'?t aged well|has not aged well|not aged|shows its age|old game|устарел|устарев|eskimiş|datado|anticuad|démodé|veraltet|古い|过时|老游戏)"
h2=cnt(N,dated)
print('dated-neg',len(h2),collections.Counter(r['date'][:4] for r in h2))
