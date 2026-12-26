import json,re,sys
rows=[json.loads(l) for l in open(sys.argv[1],encoding='utf-8')]
pat=re.compile(sys.argv[2],re.I)
n=0
for r in rows:
    t=r.get('text') or ''
    m=pat.search(t)
    if m:
        n+=1
        k=('P' if r['kind'].startswith('pos') else 'N')+str(r['n'])
        s=max(0,m.start()-160); e=min(len(t),m.end()+160)
        print(k, r['date'][:10], r['language'], '|', t[s:e].replace('\n',' '))
print('hits',n)
