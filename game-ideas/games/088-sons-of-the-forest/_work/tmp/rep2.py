import sys,io,json
f=sys.argv[1]; pairs=json.load(sys.stdin)
t=io.open(f,encoding='utf-8').read()
for a,b in pairs:
    c=t.count(a)
    if c!=1: print('!!',c,a[:70]); continue
    t=t.replace(a,b)
io.open(f,'w',encoding='utf-8').write(t); print('done',f)
