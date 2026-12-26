import sys,json; sys.path.insert(0,r'D:\Omar Games\games\023-animal-crossing-new-horizons\_work\tmp')
from db import load
from collections import Counter
a=load('artwork-json'); print(Counter((x['genuine'],x['category']) for x in a)); print([ (x['name'],x['genuine'],x.get('artist'),x.get('realArtworkTitle')) for x in a[:4]])
f=load('fossils-json'); print(Counter(x.get('fossilGroup') for x in f).most_common(30))
g=load('gyroids-json'); print([(x['name'],len(x.get('variations') or [])) for x in g][:5], sum(len(x.get('variations') or []) for x in g))
r=load('recipes-json')
def src(x):
    s=x.get('source'); return s[0] if isinstance(s,list) else s
print(Counter(src(x) for x in r).most_common(22))
t=load('tools-goods-json'); seen=set()
for x in t:
    n=x['name']
    if n in seen: continue
    seen.add(n)
    print(n,'|',x.get('uses'),'|',(x.get('source') or ['?'])[0] if isinstance(x.get('source'),list) else x.get('source'))
