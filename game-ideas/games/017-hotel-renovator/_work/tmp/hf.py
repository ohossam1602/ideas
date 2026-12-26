import json,re,random
rx=re.compile(r'(?i)flipper|флиппер|флипер|房产达人|房產達人|ハウスフリッパー|하우스\s*플리퍼|\bHF2?\b|flip(p)?er')
L=[]
for l in open('reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); t=d.get('text','')
    if d['n'].startswith('P') and rx.search(t): L.append(d)
print(len(L))
random.seed(17); S=random.sample(L,40)
for d in S:
    t=d['text'].replace("\n"," "); m=rx.search(t)
    a=max(0,m.start()-90); print(d['n'], d['language'][:4], "|", t[a:m.end()+90])
