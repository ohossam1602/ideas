import json,re,sys
R=[json.loads(l) for l in open('_work/reviews/raw.jsonl')]
w=int(sys.argv[1]); mx=int(sys.argv[2])
for p in sys.argv[3:]:
    rx=re.compile(p,re.I); hits=[(x['n'],re.sub(r'\s+',' ',x['text'])) for x in R]
    hs=[(n,t) for n,t in hits if rx.search(t)]
    neg=sum(n[0]=='N' for n,_ in hs)
    print(f'\n## {p} : {len(hs)} ({neg}N/{len(hs)-neg}P)')
    for n,t in hs[:mx]:
        m=rx.search(t); print(f' {n}: {t[max(0,m.start()-w):m.end()+w]}')
