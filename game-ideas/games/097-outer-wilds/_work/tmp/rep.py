import sys,json
p=sys.argv[1]; t=open(p,encoding='utf8').read()
for a,b in json.load(open(sys.argv[2],encoding='utf8')):
    c=t.count(a)
    if c!=1: print('COUNT',c,'|',a[:80])
    else: t=t.replace(a,b)
open(p,'w',encoding='utf8').write(t)
