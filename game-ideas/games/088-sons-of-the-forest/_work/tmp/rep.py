import sys,json
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
for a,b in json.load(open(sys.argv[2],encoding='utf-8')):
    if s.count(a)!=1: print('COUNT',s.count(a),a[:70])
    s=s.replace(a,b)
open(p,'w',encoding='utf-8').write(s)
