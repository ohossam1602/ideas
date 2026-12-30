# prints the word hits of one theme with their surroundings, to be read one by one
import json,re,sys
sys.path.insert(0,'/home/user/gmwork/games/078-wobbly-life/_work/tmp')
from pos import T,P
key,b,a,mx=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
only=set(sys.argv[5].split(',')) if len(sys.argv)>5 else None
rx=[v for k,v in T.items() if k.startswith(key)][0]
n=0
for d in P:
    t=' '.join(d['text'].split())
    ms=list(re.finditer(rx,t,re.I))
    if not ms: continue
    n+=1
    if only and d['n'] not in only: continue
    out=[];last=-1
    for m in ms:
        if m.start()<last: continue
        s=max(0,m.start()-b); e=min(len(t),m.end()+a)
        out.append(t[s:e]); last=e
        if len(out)>=mx: break
    print(d['n']+':',' | '.join(out))
print(n)
