import json,re,sys
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
kind=sys.argv[1]; rx=re.compile(sys.argv[2],re.I); n=int(sys.argv[3]); 
c=0
for r in sorted(R,key=lambda r:-r.get('helpful',0)):
    if r.get('kind')!=kind or r.get('language')!='english': continue
    t=' '.join((r.get('text') or '').split()); m=rx.search(t)
    if not m: continue
    a=max(0,m.start()-110); print(r['n'],r.get('helpful'),r.get('date'),'|',t[a:m.end()+130]); c+=1
    if c>=n: break
