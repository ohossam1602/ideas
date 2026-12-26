import json, re, sys
rows = [json.loads(l) for l in open('reviews/raw.jsonl', encoding='utf-8')]
from collections import Counter
print('rows', len(rows), Counter((r.get('kind')) for r in rows), 'with text', Counter(r.get('kind') for r in rows if (r.get('text') or '').strip()))
ids = [r['n'] for r in rows]
print('dup', [k for k, v in Counter(ids).items() if v > 1][:5])
by = {r['n']: r for r in rows}
def show(n, keys, width=230, maxn=3, full=False):
    r = by.get(n)
    if not r: print(n, 'MISSING'); return
    t = ' '.join((r.get('text') or '').split())
    lang = r.get('language')
    if full or len(t) <= width * 2:
        print(n, lang, len(t), '|', t[:width * 3]); return
    hits = [m.start() for m in re.finditer(keys, t, re.I)][:maxn]
    if not hits:
        print(n, lang, len(t), '| (no key hit) ', t[:width * 2]); return
    out = ' .. '.join(t[max(0, h - width // 2): h + width // 2] for h in hits)
    print(n, lang, len(t), '|', out)
for spec in sys.argv[1:]:
    n, keys = spec.split('=', 1)
    show(n, keys)
