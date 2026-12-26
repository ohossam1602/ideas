import json, re, datetime, glob, io
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8') if l.strip()]
for r in rows:
    if r.get('n') in ('N249','N253','N204','N294','N343','N727'):
        print(r['n'], r.get('date'), r.get('helpful'))
print('--- Epic mentions')
for r in rows:
    t=' '.join((r.get('text') or '').split())
    m=re.search(r"epic(?!al| fail| moment| win)\b|эпик|에픽|エピック|艾匹克|epic games|EGS\b",t,re.I)
    if m: print(r.get('n'), r.get('date')[:7], '|', t[max(0,m.start()-50):m.end()+50])
