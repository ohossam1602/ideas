# -*- coding: utf-8 -*-
# fix.py editfile.py : the editfile defines E=[(file,old,new),...]; each old must occur exactly once
import sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
R='D:/Omar Games/games/001-supermarket-simulator/'
ns={}
exec(open(sys.argv[1],encoding='utf-8').read(),ns)
ok=bad=0
for f,o,n in ns['E']:
    p=R+f; t=open(p,encoding='utf-8',newline='').read()
    if '\r\n' in t: o=o.replace('\n','\r\n'); n=n.replace('\n','\r\n')
    c=t.count(o)
    if c!=1: print('BAD',f,c,o[:90]); bad+=1; continue
    open(p,'w',encoding='utf-8',newline='').write(t.replace(o,n)); ok+=1
print('ok',ok,'bad',bad)
