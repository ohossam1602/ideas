import sys,json
G='/home/claude/run/game-ideas/games/090-the-long-dark/'
R=json.load(open(sys.argv[1])); bad=0
for f in R:
    t=open(G+f).read()
    for a,b in R[f]:
        c=t.count(a)
        if c!=1: print(f,c,'::',a[:90]); bad+=1; continue
        t=t.replace(a,b)
    open(G+f,'w').write(t)
print('bad',bad)
