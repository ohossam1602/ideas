import re,glob
src=open("D:/Omar Games/games/054-granny/_work/tmp/chk054_chain.py",encoding="utf-8").read().split("G={")[0]
src=src.replace('CRANK_CUPBOARDS = sys.argv[1]=="bars"','CRANK_CUPBOARDS=False')
exec(src)
def cellar(place):
    b=place.lower()
    return "spider cellar" in b or "chest puzzle" in b or re.search(r"\bsc\b",b) is not None
goals={"door Easy":[["hammer","padlock key","master key",w] for w in("cutting pliers","chain cutter")],
"door Normal":[["hammer","padlock key","master key","padlock code",w] for w in("cutting pliers","chain cutter")],
"door Extreme":[["hammer","padlock key","master key","padlock code","battery","screwdriver",w] for w in("cutting pliers","chain cutter")],
"car":[["engine part","wrench","spark plug","car battery","gasoline can","car key","padlock key"]]}
_req=req
def req2(place):
    if cellar(place): return []
    return _req(place)
globals()["req"]=req2
for g,alts in goals.items():
    out=[]
    for n in range(1,6):
        sols=[solve(a,n) for a in alts]
        sols=[s for s in sols if s]
        if sols:
            s=min(sols,key=len); out.append("WITHOUT CELLAR (%d items)"%len(s))
        else: out.append("needs cellar")
    print(g,out)
for n in range(1,6):
    print(n,{i:p for i,p in P[n].items() if cellar(p)})

globals()["req"]=_req
import collections
for n in range(1,6):
    c=collections.Counter()
    for i,p in P[n].items():
        if i=="screwdriver": c["ledge"]+=1; continue
        a=_req(p)
        if a==[[]]: c["open house"]+=1
        elif a==[["hammer"]]: c["planks"]+=1
        elif a==[["book"]]: c["open spider cellar"]+=1
        else: c["lock"]+=1
    print(n,len(P[n]),dict(c))
