import json,re
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
pos=[r for r in rows if r['kind']=='positive' and len((r['text'] or ''))>=3]
p=re.compile(r'real (life|aquarium|tank)|in real|irl|own (an )?aquarium|afford|echtes aquarium|vraie vie|vida real|настоящ|现实|現実|현실|gerçek',re.I)
hit=[r for r in pos if p.search(r['text'] or '')]
sub=[r for r in hit if not re.search(r'real (life|aquarium|tank)|in real|\birl\b|own (an )?aquarium|afford|echtes aquarium|vraie vie|vida real|настоящ|现实|現実|현실|gerçek',r['text'],re.I)]
print(len(hit),'hits; only inside other words (irl):',len(sub),[re.search(r'\S*irl\S*',r['text'],re.I).group(0) for r in sub])
for r in hit:
    if r in sub: continue
    m=p.search(r['text']); t=r['text']
    print('P'+str(r['n']).lstrip('PN'),t[max(0,m.start()-60):m.end()+60].replace(chr(10),' '))
