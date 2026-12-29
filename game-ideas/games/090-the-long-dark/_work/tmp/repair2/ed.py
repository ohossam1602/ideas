# ed.py FILE < json list of [old,new]; each old must stand exactly once
import sys,json
G='/home/claude/run/game-ideas/games/090-the-long-dark/'
def ed(f,L):
    t=open(G+f).read();bad=0
    for o,n in L:
        c=t.count(o)
        if c!=1: print('!!',f,c,o[:80]);bad+=1;continue
        t=t.replace(o,n)
    open(G+f,'w').write(t); print(f,len(L)-bad,'of',len(L))
