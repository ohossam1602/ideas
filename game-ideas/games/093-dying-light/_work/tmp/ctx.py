import sys; sys.path.insert(0,".")
import re,sys
from count import D
rx=re.compile(sys.argv[1],re.I);side=sys.argv[2];w=int(sys.argv[3])
n=0
for i,(a,d,l,t) in D.items():
    if a!=side: continue
    m=rx.search(t)
    if m:
        n+=1;s=max(0,m.start()-w)
        print(i,d[2:],l[:2],t[s:m.end()+w])
print('HITS',n)
