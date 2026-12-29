import json,re,sys
R={r['n']:r for r in (json.loads(l) for l in open('/home/user/gmwork/games/091-grounded/_work/reviews/raw.jsonl'))}
w=int(sys.argv[1])
for a in sys.argv[2:]:
    n,pat=a.split('=',1); r=R[n]; t=' '.join(r['text'].split())
    print(f"## {n} {r['date'][:10]} {r.get('lang','')} len{len(t)}")
    k=0; last=-1
    for m in re.finditer(pat,t,re.I):
        if m.start()<last: continue
        print('  ..',t[max(0,m.start()-w):m.end()+w]); last=m.end()+w; k+=1
        if k>=4: break
    if not k: print('  (no hit)')
