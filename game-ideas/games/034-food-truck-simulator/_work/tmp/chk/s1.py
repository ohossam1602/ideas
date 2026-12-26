import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'r.py'),encoding='utf-8').read())
from collections import Counter
print(len(R), Counter(r['kind'] for r in R), len(D))
neg=[r for r in R if r['kind']=='negative']; pos=[r for r in R if r['kind']=='positive']
print('neg median hours_total',statistics.median([r['hours_total'] for r in neg]),'then',statistics.median([r['hours_then'] for r in neg]))
print('neg total<2h',sum(1 for r in neg if r['hours_total']<2),'then<2',sum(1 for r in neg if r['hours_then']<2))
print('refunded',sum(1 for r in R if r['refunded']))
print('dates',min(r['date'] for r in R),max(r['date'] for r in R))
print('langs',len(set(r['language'] for r in R)))
m=Counter(r['date'][:7] for r in R if r.get('developer_answer'))
print('dev answers',sum(m.values()),sorted(m.items()))
