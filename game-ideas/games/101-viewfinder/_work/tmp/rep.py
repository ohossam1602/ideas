import sys,json
# usage: rep.py FILE  (pairs JSON on stdin)
p=sys.argv[1];s=open(p).read()
for a,b in json.load(sys.stdin):
    n=s.count(a)
    if n!=1: print('!!',n,a[:70])
    else: s=s.replace(a,b)
open(p,'w').write(s)
