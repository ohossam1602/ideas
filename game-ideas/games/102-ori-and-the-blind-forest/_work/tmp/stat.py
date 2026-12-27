import json,sys
L=[json.loads(l) for l in open(sys.argv[1],encoding='utf8')]
print(len(L),L[0].keys())
ch=lambda t:sum(1 for c in t if ord(c)>0x2e80)
tot=0;cjk=0;b=[0]*6
for r in L:
    t=r.get('text') or r.get('review') or ''
    tot+=len(t);cjk+=ch(t)
    b[0]+=len(t)<=400;b[1]+=400<len(t)<=800;b[2]+=800<len(t)<=1500;b[3]+=1500<len(t)<=3000;b[4]+=len(t)>3000
print(tot,cjk,b)
