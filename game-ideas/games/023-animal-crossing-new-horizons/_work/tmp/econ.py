import sys; sys.path.insert(0,r'D:\Omar Games\games\023-animal-crossing-new-horizons\_work\tmp')
from db import load
for k in ('fish-json','insects-json','sea-20creatures-json'):
    d=load(k); top=sorted(d,key=lambda x:-x['sell'])[:6]; low=sorted(d,key=lambda x:x['sell'])[:2]
    print(k,len(d),'top',[(x['name'],x['sell']) for x in top],'low',[(x['name'],x['sell']) for x in low])
a=load('achievements-json'); tot=0;n=0;tiers=0
for x in a:
    for t,v in x.get('tiers',{}).items():
        tiers+=1; tot+=int(v.get('reward') or 0)
print('achievements',len(a),'tiers',tiers,'total miles',tot)
f=load('fossils-json'); print('fossils',len(f), 'top', sorted(((x['name'],x['sell']) for x in f),key=lambda z:-z[1])[:5], 'sum', sum(x['sell'] for x in f))
