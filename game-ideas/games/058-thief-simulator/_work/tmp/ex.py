import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
d={}
for l in open(sys.argv[1],encoding='utf-8'):
    r=json.loads(l); d[r['n']]=r
for a in sys.argv[2:]:
    n,p=a.split(':',1); r=d[n]; t=' '.join(r['text'].split())
    print('###',n,r['date'],'votes',r['helpful'],r['language'],r['hours_then'],'len',len(t))
    last=-1
    hit=False
    for m in re.finditer(p,t,re.I):
        if m.start()<last: continue
        hit=True; print('   ...',t[max(0,m.start()-170):m.end()+260]); last=m.end()+260
    if not hit: print('   NO HIT')
