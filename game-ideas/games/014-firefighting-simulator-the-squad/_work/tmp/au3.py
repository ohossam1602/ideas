import json,re
rows=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
rows=[r for r in rows if r.get('n')]
res={}
for r in rows:
    t=r['text']
    m=re.search(r'\{\s*Audio\s*\}-*\s*/?\s*([^/{]{0,60})',t)
    if m:
        res[r['n']]=m.group(1).strip()
    elif re.search(r'\{\s*Audio',t):
        res[r['n']]='?'
for k,v in res.items():
    print(k,v)
print(len(res))
