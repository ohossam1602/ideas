import sys,json
# usage: patch.py file pairs.json
p,q=sys.argv[1],sys.argv[2]
t=open(p,encoding='utf-8').read()
for a,b in json.load(open(q,encoding='utf-8')):
    c=t.count(a)
    if c!=1: print('COUNT',c,a[:90])
    t=t.replace(a,b)
open(p,'w',encoding='utf-8').write(t)
