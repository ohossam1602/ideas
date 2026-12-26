import json, re
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8') if l.strip()]
rx=r"update|patch|обновлен|обнова|更新|actualiza|mise à jour|atualiza|aktualisier|업데이트|アップデート|since the (new|last)"
for r in rows:
    n=r.get('n') or ''
    if not n.startswith('N'): continue
    t=' '.join((r.get('text') or '').split())
    m=re.search(rx,t,re.I)
    if m: print(n, r['date'][:7], '|', t[max(0,m.start()-70):m.end()+70])
