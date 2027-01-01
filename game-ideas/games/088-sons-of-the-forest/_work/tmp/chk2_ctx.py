import json,re,sys
B='/home/user/gmwork/games/088-sons-of-the-forest/'
d={}
for l in open(B+'_work/reviews/raw.jsonl',encoding='utf8'):
    r=json.loads(l)
    if r.get('n'): d[r['n']]=r
import glob
w=int(sys.argv[1]); pairs=sys.argv[2:]
for p in pairs:
    n,rx=p.split('~',1)
    r=d.get(n)
    if not r: print('##',n,'NONE');continue
    t=r['text'].replace('\n',' / ')
    print('##',n,r['date'],r['language'],r['hours_then'],'h len',len(t))
    ms=list(re.finditer(rx,t,re.I))
    if not ms: print('   -- NO HIT; start:',t[:400])
    last=-1
    for m in ms[:6]:
        if m.start()<last: continue
        a=max(0,m.start()-w); b=min(len(t),m.end()+w); last=b
        print('   ...',t[a:b])
