import json,statistics
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
pos=[r for r in rows if r['kind']=='positive']; neg=[r for r in rows if r['kind']=='negative']
print(len(pos),len(neg))
print('free pos',sum(r['free'] for r in pos),'free neg',sum(r['free'] for r in neg))
ref=[r for r in neg if r['refunded']]; print('refunded neg',len(ref),'pos',sum(r['refunded'] for r in pos))
print('median hours_then refunded neg', statistics.median(r['hours_then'] for r in ref), 'total', statistics.median(r['hours_total'] for r in ref))
for key in ('hours_then','hours_total'):
    v=sorted(r[key] for r in rows)
    q=statistics.quantiles(v,n=4)
    print(key,'median',statistics.median(v),'quartiles',q)
from collections import Counter
m=Counter((r['date'][:7], r['kind']) for r in rows)
def per(a,b):
    p=sum(c for (d,k),c in m.items() if a<=d<=b and k=='positive'); n=sum(c for (d,k),c in m.items() if a<=d<=b and k=='negative'); return p,p+n, round(100*p/(p+n),1)
print('jul24',per('2024-07','2024-07'),'aug24',per('2024-08','2024-08'),'sep+',per('2024-09','2027-01'))
top=max(neg,key=lambda r:r['helpful']); print('most helpful neg',top['n'],top['helpful'],top['text'][:200])
