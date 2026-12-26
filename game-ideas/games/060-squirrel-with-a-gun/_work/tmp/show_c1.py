import json,re,sys
R=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
rx=re.compile(sys.argv[1],re.I); kind=sys.argv[2]; n=int(sys.argv[3]); w=int(sys.argv[4])
c=0
for r in R:
    if r['kind']!=kind: continue
    t=r.get('text','')
    m=rx.search(t)
    if m:
        s=max(0,m.start()-w); print(r['n'], t[s:m.end()+w].replace('\n',' '))
        c+=1
        if c>=n: break
print('total',sum(1 for r in R if r['kind']==kind and rx.search(r.get('text',''))))
