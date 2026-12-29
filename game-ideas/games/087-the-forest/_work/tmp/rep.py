import sys,json
f,j=sys.argv[1:3]
s=open(f).read()
for a,b in json.load(open(j)):
    c=s.count(a)
    if c!=1: print('!!',c,a[:80]); continue
    s=s.replace(a,b)
open(f,'w').write(s)
