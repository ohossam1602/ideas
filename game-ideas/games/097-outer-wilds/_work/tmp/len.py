import json,sys
rows=[json.loads(l) for l in open(sys.argv[1],encoding='utf8')]
print(rows[0].keys()); print(rows[0])
import collections
b=collections.Counter()
for r in rows:
    L=len(r.get('text','')); b[(r['n'][0], min(L//500*500,8000))]+=1
for k in sorted(b): print(k,b[k])
