import json,re
B='/home/user/gmwork/games/046-bramble-the-mountain-king/_work/'
d=[json.loads(l) for l in open(B+'reviews/raw.jsonl')]
def cnt(p,fl=re.I):
    r=re.compile(p,fl); n=[x['n'] for x in d if x['n'][:1]=='N' and r.search(x['text'] or '')]; q=[x['n'] for x in d if x['n'][:1]=='P' and r.search(x['text'] or '')]
    return n,q
for p in [r'little\s*nightmare|小小梦魇|小小夢魘|リトルナイトメア|리틀\s?나이트|кошмарик|little night', r'\blimbo\b|лимбо|림보', r'brothers|two sons']:
    n,q=cnt(p); print(p[:20],len(n),len(q))
t={}
for f in ('tags-neg.txt','tags-pos.txt'):
    for l in open(B+f):
        a=l.split()
        if a and re.match(r'[NP]\d+$',a[0]): t[a[0]]=a[1:]
from collections import Counter
cn=Counter(x for k,v in t.items() if k[0]=='N' for x in v); cp=Counter(x for k,v in t.items() if k[0]=='P' for x in v)
print(cn); print(cp)
g=[k for k,v in t.items() if k[0]=='N' and any('GORE' in x for x in v)]
print(len(g),g)
for k in 'N169 N204 N250 N300 N394 N425 N372 N206'.split(): print(k,t.get(k))
print('texts neg',sum(1 for x in d if x['n'][:1]=='N'),'pos',sum(1 for x in d if x['n'][:1]=='P'))
n,q=cnt(r'satan|occult|оккульт|сатан|демон|ритуал|ritual|witchcraft|撒旦|邪教|sekt|cult\b|sacrific'); print('satan',n,q)
