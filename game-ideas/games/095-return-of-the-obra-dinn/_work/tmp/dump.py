import json,sys
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
print(len(rows), rows[0].keys())
import collections
for p in 'NP':
    r=[x for x in rows if x['n'].startswith(p)]
    L=[len(x.get('text') or x.get('review') or '') for x in r]
    print(p,len(r),sum(L),max(L),sum(1 for l in L if l>900),sum(1 for l in L if l>3000), sum(min(l,3000) for l in L))
