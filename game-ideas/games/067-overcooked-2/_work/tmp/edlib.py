import sys
B='/home/user/gmwork/games/067-overcooked-2/'
def run(edits):
    T={}; bad=0
    for f,o,n in edits:
        t=T.get(f) or open(B+f,encoding='utf8').read()
        c=t.count(o)
        if c!=1: print('!!',f,c,o[:80]); bad+=1; T[f]=t; continue
        T[f]=t.replace(o,n)
    if bad: print('nothing written'); return
    for f,t in T.items(): open(B+f,'w',encoding='utf8').write(t)
    print('ok',len(edits))
