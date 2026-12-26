import re,glob
f=glob.glob("D:/Omar Games/games/054-granny/_work/pages/steamcommunity-com-sharedfiles-filedetails-id-3004897607*")[0]
s=open(f,encoding="utf-8").read()
P={}
for m in re.finditer(r"Preset #(\d)\n\n(.*?)(?=\n\nPreset #|\n\nThe End)",s,re.S):
    rows=[x.split("=",1) for x in m.group(2).split("\n") if "=" in x]
    if len(rows)<10: continue
    P[int(m.group(1))]={a.strip().replace("pilers","pliers"):b.strip() for a,b in rows}
import sys
CRANK_CUPBOARDS = sys.argv[1]=="bars"
WEAPON=[["weapon key"],["barrel","buttstock","trigger"]]
def req(place):
    b=place.lower()
    if "cogwheel safe" in b: return [["playhouse key","red cogwheel","orange cogwheel"]]
    if b=="inside the safe": return [["safe key"]]
    if "sc screwdriver" in b: return [["screwdriver","book"]]
    if "screwdriver safe" in b: return [["screwdriver"]]
    if "crow cage" in b: return [["birdseed"]]
    if "trunk" in b: return [["car key"]]
    if "in the well" in b: return [["winch handle"]]
    if "melon" in b and "spider cellar" not in b: return [["melon"]]
    if "ventilator" in b: return [["cutting pliers","hammer"]]
    if "special room" in b: return [["special key","meat"]]+[["special key"]+w for w in WEAPON]
    if "chest puzzle" in b: return [["book"]] if CRANK_CUPBOARDS else [["book","wheel crank"]]
    if "stair closet" in b or "staircloset" in b: return [["remote control"]]
    if "sewer cell" in b or "foyer" in b: return WEAPON
    if "nursery" in b or "abandoned closet" in b or b.startswith("jail"): return [["hammer"]]
    if "spider cellar - in the cupboard" in b: return [["book","wheel crank"]] if CRANK_CUPBOARDS else [["book"]]
    if "spider cellar" in b: return [["book"]]
    return [[]]
def solve(goals,n):
    best=[None]
    def rec(todo,have):
        if best[0] is not None and len(have)>=len(best[0]): return
        if not todo:
            got=set(); ch=True
            while ch:
                ch=False
                for i in have:
                    if i in got: continue
                    alts=WEAPON if i=="screwdriver" else req(P[n][i])
                    if any(set(a)<=got for a in alts): got.add(i); ch=True
            if got==have: best[0]=set(have)
            return
        i=todo[0]; rest=todo[1:]
        if i in have: return rec(rest,have)
        alts=WEAPON if i=="screwdriver" else req(P[n][i])
        for a in alts:
            rec(rest+[x for x in a if x not in have],have|{i})
    rec(list(goals),set())
    return best[0]
G={"door Easy":[["hammer","padlock key","master key",w] for w in("cutting pliers","chain cutter")],
"door Normal":[["hammer","padlock key","master key","padlock code",w] for w in("cutting pliers","chain cutter")],
"door Extreme":[["hammer","padlock key","master key","padlock code","battery","screwdriver",w] for w in("cutting pliers","chain cutter")],
"car":[["engine part","wrench","spark plug","car battery","gasoline can","car key","padlock key"]],
"pipe":[["book","rusty padlock key","chain cutter","wooden stick"]]}
for g,alts in G.items():
    out=[]
    for n in range(1,6):
        best=None
        for a in alts:
            x=solve(a,n)
            if x and (best is None or len(x)<len(best)): best=x
        out.append(len(best) if best else "-")
    print(f"{g:13}",out)
