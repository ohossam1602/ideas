import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'r.py'),encoding='utf-8').read())
from collections import Counter
c=Counter(r['n'] for r in R)
d=[(k,v) for k,v in c.items() if v>1]
print(len(d), d[:10])
print(sum(1 for r in R if r['n'] in ('',None)))
ref=[r for r in R if r['refunded']]
print('ref by kind',Counter(r['kind'] for r in ref))
print('ref with n',[r['n'] for r in ref if r['n'] and r['n']!='-'][:80])
