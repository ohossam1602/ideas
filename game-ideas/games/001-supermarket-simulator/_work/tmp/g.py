# -*- coding: utf-8 -*-
# g.py "regex" [width] [max]  : search all reviews, show the surroundings
import re, json, sys, io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
root='D:/Omar Games/games/001-supermarket-simulator/'
rx=re.compile(sys.argv[1],re.I|re.S); w=int(sys.argv[2]) if len(sys.argv)>2 else 120; mx=int(sys.argv[3]) if len(sys.argv)>3 else 60
k=0; hits=set()
for l in open(root+'_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); t=r['text'].replace('\n',' / ')
    ms=list(rx.finditer(t))
    if not ms: continue
    hits.add(r['n'])
    last=-1
    for m in ms[:3]:
        if m.start()<last: continue
        k+=1
        if k<=mx:
            a=max(0,m.start()-w); b=min(len(t),m.end()+w); last=b
            print(f"{r['n']} {r['date']} {r['hours_total']}h {r['language'][:3]} h{r['helpful']}: ...{t[a:b]}...")
print('HITS',k,'REVIEWS',len(hits), 'neg',sum(1 for x in hits if x[0]=='N'),'pos',sum(1 for x in hits if x[0]=='P'))
