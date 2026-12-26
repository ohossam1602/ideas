# usage: ed.py spec.py   (spec defines E = {file: [(old,new),...]})
import sys,glob
base='D:/Omar Games/games/013-bakery-simulator/'
ns={}; exec(open(sys.argv[1],encoding='utf-8').read(),ns)
for f,pairs in ns['E'].items():
    p=glob.glob(base+f+'-*.md')[0] if f.isdigit() else base+f
    t=open(p,encoding='utf-8').read(); ok=0
    for old,new in pairs:
        c=t.count(old)
        if c!=1: print('FAIL',f,c,old[:90]); continue
        t=t.replace(old,new); ok+=1
    open(p,'w',encoding='utf-8',newline='').write(t); print(f,ok,'of',len(pairs))
