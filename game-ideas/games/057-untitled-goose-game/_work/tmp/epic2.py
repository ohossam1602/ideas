import json, re
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8') if l.strip()]
out=[]
for r in rows:
    n=r.get('n') or ''
    if not n.startswith('N'): continue
    t=' '.join((r.get('text') or '').split())
    m=re.search(r"\bepic\b(?! fail| moment| win)|\beg[sS]\b|эпик|에픽|エピック|艾匹克|exclusiv|эксклюзив|独占|獨佔|独佔|exclusivi|exklusiv", t, re.I)
    if m: out.append((n, r.get('date')[:10], t[max(0,m.start()-60):m.end()+60]))
for o in out: print(o[0], o[1], '|', o[2])
print(len(out))
