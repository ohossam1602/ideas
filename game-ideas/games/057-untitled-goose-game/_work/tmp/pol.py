import json, re
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8') if l.strip()]
rx=r"politic|politik|политик|política|politique|palest|палест|巴勒斯坦|israel|израил|以色列|boycott|бойкот|woke|terror|террор|game awards|\btga\b|microsoft|майкрософт|微软|微軟|genocide|геноцид|zionis|сионис|antisemit|anti-semit"
cnt={'dec':[], 'before':[]}
for r in rows:
    n=r.get('n') or ''
    if not n.startswith('N'): continue
    t=' '.join((r.get('text') or '').split())
    m=re.search(rx,t,re.I)
    if m:
        k='dec' if r.get('date','')>='2026-12-01' else 'before'
        cnt[k].append((n, r['date'][:10], t[max(0,m.start()-40):m.end()+40]))
for k,v in cnt.items():
    print(k, len(v))
    if k=='before':
        for o in v: print(o)
print([o[0] for o in cnt['dec']])
