import sys,json
# usage: rep.py file < json list of [old,new]
p=sys.argv[1]; s=open(p,encoding='utf8').read()
for o,n in json.load(sys.stdin):
    c=s.count(o)
    if c!=1: print('!!',c,o[:70])
    s=s.replace(o,n)
open(p,'w',encoding='utf8').write(s)
