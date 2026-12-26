import json, sys, re
rows = {}
with open('D:/Omar Games/games/050-white-shadows/_work/reviews/raw.jsonl', encoding='utf-8') as f:
    for line in f:
        r = json.loads(line)
        rows[r['n']] = r
out = sys.stdout
out.reconfigure(encoding='utf-8')

def head(r):
    return f"[{r['n']} {r['date'][:7]} {r['hours_then']}h {r['language'][:5]}]"

mode = sys.argv[1]
if mode == 'show':
    limit = int(sys.argv[2])
    for i in sys.argv[3:]:
        r = rows.get(i)
        if not r:
            print(i, 'NOT FOUND'); continue
        t = re.sub(r'\s+', ' ', r['text']).strip()
        print(head(r), t[:limit] + (' ...(+%d)' % (len(t) - limit) if len(t) > limit else ''))
elif mode == 'near':
    pat = re.compile(sys.argv[2], re.I)
    for i in sys.argv[3:]:
        r = rows.get(i)
        t = re.sub(r'\s+', ' ', r['text']).strip()
        hits = [m for m in pat.finditer(t)]
        if not hits:
            print(head(r), 'NO HIT | ' + t[:200]); continue
        m = hits[0]
        print(head(r), '...' + t[max(0, m.start() - 150): m.end() + 150] + '...')
elif mode == 'count':
    pat = re.compile(sys.argv[2], re.I)
    res = {'positive': [], 'negative': []}
    for r in rows.values():
        if pat.search(r['text'] or ''):
            res[r['kind']].append(r['n'])
    for k, v in res.items():
        print(k, len(v))
    if len(sys.argv) > 3:
        print(' '.join(res[sys.argv[3]][:int(sys.argv[4])]))
