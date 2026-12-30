import re,sys
sys.path.insert(0,'/home/user/gmwork/games/078-wobbly-life/_work/tmp')
from pos import P
rx=re.compile(sys.argv[1],re.I); b,a=int(sys.argv[2]),int(sys.argv[3]); n=0
for d in P:
    t=' '.join(d['text'].split()); m=rx.search(t)
    if m: n+=1; print(d['n']+':',t[max(0,m.start()-b):m.end()+a])
print(n)
