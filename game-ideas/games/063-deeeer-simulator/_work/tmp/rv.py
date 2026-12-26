import json,sys,re
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
def show(r,full=True,w=700):
    n=r.get('n'); t=(r.get('review') or r.get('text') or '').replace('\n',' ')
    meta={k:r.get(k) for k in r if k not in ('review','text','n')}
    print(n, '|', t if full else t[:w])
if sys.argv[1]=='ids':
    want=sys.argv[2:]
    by={r['n']:r for r in rows}
    for i in want:
        if i in by:
            r=by[i]; t=(r.get('review') or r.get('text') or '').replace('\n',' ')
            extra=[f"{k}={r[k]}" for k in r if k in ('lang','language','hours','playtime','up','votes','votes_up','date','created')]
            print(i,'|',' '.join(extra),'|',t[:1500])
        else: print(i,'| MISSING')
elif sys.argv[1]=='find':
    rx=re.compile(sys.argv[2],re.I); side=sys.argv[3] if len(sys.argv)>3 else ''
    lim=int(sys.argv[4]) if len(sys.argv)>4 else 40
    c=0
    for r in rows:
        n=r['n']
        if side=='neg' and not n.startswith('N'): continue
        if side=='pos' and not n.startswith('P'): continue
        t=(r.get('review') or r.get('text') or '').replace('\n',' ')
        m=rx.search(t)
        if m:
            c+=1
            if c<=lim:
                s=max(0,m.start()-200); print(n,'|',t[s:s+450])
    print('TOTAL matches',c)
