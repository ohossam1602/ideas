import sys
sys.path.insert(0,'/home/claude/gmwork/games/066-surgeon-simulator/_work/tmp')
from cnt import R,T
from collections import Counter
for side in 'NP':
    ks=[k for k in T if k[0]==side and 'V' in T[k]]
    print(side,len(ks),sorted(Counter(R[k]['date'][:4] for k in ks).items()))
    print([k for k in ks if R[k]['date'][:4]<'2017'])
print('N8',T.get('N8'),'P10',T.get('P10'),'P26',T.get('P26'))
for k in 'P68 P158 P453 P898'.split(): print(k,T.get(k))
print([k for k in T if k[0]=='N' and 'u' in T[k]])
print('late N 2023-26', sum(1 for k in R if k[0]=='N' and R[k]['date'][:4]>='2023'))
import csv,re
y={}
for l in open('/home/claude/gmwork/games/066-surgeon-simulator/_work/steam/review-history.tsv'):
    p=l.rstrip().split('\t')
    if re.match(r'\d{4}-\d\d',p[0]): a=y.setdefault(p[0][:4],[0,0]); a[0]+=int(p[1]); a[1]+=int(p[2])
for k,(a,b) in y.items(): print(k,a,b,round(100*a/(a+b),2))
