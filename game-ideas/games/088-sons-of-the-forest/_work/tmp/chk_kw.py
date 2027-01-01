import json,re,sys
w=int(sys.argv[1]); mx=int(sys.argv[2])
R=[json.loads(l) for l in open('/home/user/gmwork/games/088-sons-of-the-forest/_work/reviews/raw.jsonl')]
for p in sys.argv[3:]:
    rx=re.compile(p,re.I); hits=[]
    for r in R:
        t=(r.get('text') or r.get('review') or '').replace('\n',' ')
        ms=list(rx.finditer(t))
        if ms: hits.append((r['n'],r['date'],ms,t))
    print('=====',p,len(hits),'reviews; neg',sum(h[0][0]=='N' for h in hits))
    for n,d,ms,t in hits[:mx]:
        last=-999
        for m in ms[:3]:
            if m.start()-last<w: continue
            last=m.start()
            print(f'  [{n} {d}] …{t[max(0,m.start()-w):m.end()+w]}…')
