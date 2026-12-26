import json
C=json.load(open(r'D:/Omar Games/games/034-food-truck-simulator/_work/cand.json',encoding='utf-8'))
from collections import defaultdict
S=defaultdict(list)
for c in C:
    S[c.get('sheet')].append((c['id'],'K' if c.get('kept') else '-',c['w'],c.get('title','')[:28],c.get('page','')[-40:]))
for s in sorted(S,key=lambda x:(x is None,x)):
    print('SHEET',s,' | '.join(f"{i}{k} {t}" for i,k,w,t,p in S[s]))
