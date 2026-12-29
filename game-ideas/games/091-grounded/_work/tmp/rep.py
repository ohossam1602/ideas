import sys,json
p=sys.argv[1]; s=open(p,encoding='utf8').read()
pairs=json.load(open(sys.argv[2],encoding='utf8'))
for a,b in pairs:
    if s.count(a)!=1: print('COUNT',s.count(a),':',a[:80]); continue
    s=s.replace(a,b)
open(p,'w',encoding='utf8').write(s)
