import sys,glob
G="/home/claude/gmwork/games/069-gang-beasts/"
def run(name,pairs):
    f=G+name if "/" in name else glob.glob(G+name+"*.md")[0]
    t=open(f).read(); bad=0
    for a,b in pairs:
        c=t.count(a)
        if c!=1: print("!!",c,name,a[:90]); bad+=1; continue
        t=t.replace(a,b)
    open(f,"w").write(t); print(name,len(pairs)-bad,"of",len(pairs))
