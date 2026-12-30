# applies exact replacements: each old text must stand exactly once
import sys,json
base='/home/user/gmwork/games/078-wobbly-life/'
def run(E):
    bad=0; T={}
    for f,old,new in E:
        t=T.get(f) or open(base+f,encoding='utf8').read()
        c=t.count(old)
        if c!=1: print('!!',c,f,old[:90]); bad+=1; T[f]=t; continue
        T[f]=t.replace(old,new)
    if bad: print('nothing written,',bad,'bad'); return
    for f,t in T.items(): open(base+f,'w',encoding='utf8').write(t)
    print('written',len(E),'edits in',len(T),'files')
