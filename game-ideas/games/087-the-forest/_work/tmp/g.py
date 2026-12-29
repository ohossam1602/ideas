import json,sys,re
R=[json.loads(l) for l in open('/home/claude/gmwork/games/087-the-forest/_work/reviews/raw.jsonl')]
N=open('/home/claude/gmwork/games/087-the-forest/_work/steam/news.md').read()
k=int(sys.argv[1]); w=int(sys.argv[2])
for p in sys.argv[3:]:
    rx=re.compile(p,re.I); h=[(r['n'],re.sub(r'\s+',' ',r['text'])) for r in R if rx.search(r['text'])]
    print(f'\n@@ {p}: {len(h)} reviews')
    for n,t in h[:k]:
        m=rx.search(t)
        if m: print('  ',n,t[max(0,m.start()-w):m.end()+w])
    if k<50:
      ms=list(rx.finditer(N)); print('  NEWS',len(ms))
      for m in ms[-min(4,k):]:
        print('    -',re.sub(r'\s+',' ',N[max(0,m.start()-w):m.end()+w]))
