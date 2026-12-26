import sys,json; sys.path.insert(0,r'D:\Omar Games\games\023-animal-crossing-new-horizons\_work\tmp')
from db import load
f=load('fish-json'); x=f[0]; print(json.dumps(x['hemispheres']['north'])[:300]); print(x['whereHow'],x['shadow'])
b=load('insects-json')[0]; print(json.dumps(b['hemispheres']['north'])[:200], b['weather'], b['whereHow'])
s=load('seasons-20and-20events') if False else None
e=load('seasons-20and-20events-0af72'[:-6]); print(json.dumps(e[0],ensure_ascii=False)[:400])
from collections import Counter
print(Counter(x['type'] for x in e))
m=load('music-json'); print(m[0]['name'], Counter(x.get('source',[None])[0] if isinstance(x.get('source'),list) else x.get('source') for x in m).most_common(5))
r=load('recipes-json'); print(Counter(x.get('category') for x in r).most_common(20))
t=load('tools-goods-json'); print(len(set(x['name'] for x in t)))
