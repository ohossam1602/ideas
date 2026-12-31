import sys,datetime
sys.path.insert(0,'/home/claude/gmwork/games/066-surgeon-simulator/_work/tmp')
from cnt import R,T
from collections import Counter,defaultdict
def yr(r):
    d=r.get('date') or r.get('created') or ''
    return str(d)[:4]
print(list(R.values())[0].keys())
def per(y):
    y=int(y); return '2013-14' if y<=2014 else '2015-18' if y<=2018 else '2019-22' if y<=2022 else '2023-26'
tot=Counter(); c=defaultdict(Counter)
for k,t in T.items():
    p=per(yr(R[k])); tot[k[0],p]+=1
    for x in t: c[k[0],p][x]+=1
print(tot)
for s,ts in (('N','C J G P W E T Y V F S I H B R Z Q A s L O x'.split()),('P','h c C v r k d g t $ m y a f e S n u G'.split())):
    for x in ts:
        a=sum(1 for k,t in T.items() if k[0]==s and x in t)
        print(s,x,a,round(100*a/(995 if s=='N' else 1096),1),[ (p,c[s,p][x],round(100*c[s,p][x]/tot[s,p])) for p in ('2013-14','2015-18','2019-22','2023-26')])
WE=sum(1 for k,t in T.items() if k[0]=='N' and t&{'W','E'}); print('W or E',WE)
print('J or S',sum(1 for k,t in T.items() if k[0]=='N' and t&{'J','S'}))
print('G or F',sum(1 for k,t in T.items() if k[0]=='N' and t&{'G','F'}))
print('Only x: C&x',sum(1 for k,t in T.items() if k[0]=='N' and {'C','x'}<=t))
from collections import Counter
print(Counter(r.get('language') or r.get('lang') for r in R.values()).most_common(40))
