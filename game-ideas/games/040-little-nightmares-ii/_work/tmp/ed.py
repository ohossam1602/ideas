import importlib.util,sys,os
# ed.py EDITFILE : EDITFILE holds E=[(file,old,new),...]; each old text must stand exactly once
B='/home/user/gmwork/games/040-little-nightmares-ii/'
ns={}; exec(open(sys.argv[1],encoding='utf-8').read(),ns)
bad=0; T={}
for k,(f,o,n) in enumerate(ns['E']):
    t=T.get(f) or open(B+f,encoding='utf-8').read(); c=t.count(o)
    if c!=1: print('NOT DONE',k,f,c,'|',o[:90]); bad+=1; T[f]=t; continue
    T[f]=t.replace(o,n)
for f,t in T.items(): open(B+f,'w',encoding='utf-8').write(t)
print(len(ns['E'])-bad,'done,',bad,'not')
