import json,re,sys
rows=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
kind=sys.argv[1]; rx=re.compile(open(sys.argv[2],encoding='utf-8').read().strip(),re.I)
w=int(sys.argv[3]); mx=int(sys.argv[4]) if len(sys.argv)>4 else 2
skip=set(sys.argv[5].split(',')) if len(sys.argv)>5 else set()
n=0;ids=[]
for r in rows:
    if r['kind'][:1]!=kind[:1]: continue
    t=(r.get('text') or '').replace('\n',' ')
    rid=('P' if kind[:1]=='p' else 'N')+str(r['n']).lstrip('PN')
    if rid in skip: continue
    ms=list(rx.finditer(t))
    if not ms: continue
    n+=1; ids.append(rid)
    segs=[]; last=-1
    for m in ms:
        a=max(0,m.start()-w); b=min(len(t),m.end()+w)
        if a<=last: continue
        segs.append(t[a:b]); last=b
        if len(segs)>=mx: break
    print(rid,' … '.join(segs))
print('TOTAL',n, file=sys.stderr)
