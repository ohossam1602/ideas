import json, re, sys, random
sys.stdout.reconfigure(encoding='utf-8')
rows = [json.loads(l) for l in open(r'D:\Omar Games\games\008-pc-building-simulator\_work\reviews\raw.jsonl', encoding='utf-8') if l.strip()]
rows = [r for r in rows if r.get('n') and (r.get('text') or '').strip()]
random.seed(int(sys.argv[4]) if len(sys.argv) > 4 else 7)
rx = re.compile(sys.argv[1], re.I)
kind, k = sys.argv[2], int(sys.argv[3])
hits = [(r, m) for r in rows if r['n'][0] == kind for m in [rx.search(r['text'])] if m]
print(len(hits), 'hits')
for r, m in random.sample(hits, min(k, len(hits))):
    t = re.sub(r'\s+', ' ', r['text'])
    m = rx.search(t) or re.search('.', t)
    print(f"{r['n']}: {t[max(0, m.start() - 90):m.end() + 90]}")
