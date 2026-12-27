import sys
p=sys.argv[1]; s=open(p,encoding='utf8').read()
exec(open(sys.argv[2],encoding='utf8').read())
for a,b in R:
    if a not in s: print('MISSING:',a[:80]); continue
    if s.count(a)>1: print('MANY',s.count(a),a[:60])
    s=s.replace(a,b)
open(p,'w',encoding='utf8').write(s)
