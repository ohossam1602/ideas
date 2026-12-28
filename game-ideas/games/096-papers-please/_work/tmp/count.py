import re,collections
from itertools import groupby
def load(p):
    d={}
    for l in open(p,encoding="utf-8"):
        m=re.match(r"(\d+)\s+(\S+)",l)
        if m: d[int(m[1])]=m[2]
    return d
for p in ("tmp/codes-pos.txt","tmp/codes-neg.txt"):
    d=load(p); c=collections.Counter(); 
    for v in d.values():
        for ch in set(v): c[ch]+=1
    print(p,len(d),[k for k in range(1,max(d)+1) if k not in d][:10],c.most_common())
