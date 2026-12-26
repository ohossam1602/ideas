import json,sys,collections
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
tags={}
for l in open('../tags-neg.txt',encoding='utf-8'):
    p=l.split()
    if p: tags[p[0]]=[x for x in p[1:]]
early=[r for r in rows if r['kind']=='negative' and float(r['hours_total'] or 0)<2]
c=collections.Counter(t for r in early for t in set(tags.get(r['n'],[])))
print(len(early),'reviews under 2 h;', ', '.join(f'{k} {v}' for k,v in c.most_common(14)))
