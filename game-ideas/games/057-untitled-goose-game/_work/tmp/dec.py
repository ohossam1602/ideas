import json, re
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8') if l.strip()]
neg=[r for r in rows if (r.get('n') or '').startswith('N') and r.get('date','')>='2026-12-01']
print('negative texts dated December 2026:', len(neg))
pos=[r for r in rows if (r.get('n') or '').startswith('P') and r.get('date','')>='2026-12-01']
print('positive texts dated December 2026:', len(pos))
for r in neg:
    t=' '.join((r.get('text') or '').split())
    print(r['n'], r['date'][5:10], t[:90])
