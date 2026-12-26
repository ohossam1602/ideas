import json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
rows = [json.loads(l) for l in open(r'D:\Omar Games\games\008-pc-building-simulator\_work\reviews\raw.jsonl', encoding='utf-8') if l.strip()]
rx = re.compile(sys.argv[1], re.I)
before, after = int(sys.argv[2]), int(sys.argv[3])
want = sys.argv[4] if len(sys.argv) > 4 else 'NP'
for r in rows:
    n = r.get('n') or ''
    if n[:1] not in want:
        continue
    t = re.sub(r'\s+', ' ', r.get('text') or '')
    m = rx.search(t)
    if m:
        print(f"{n}: {t[max(0, m.start() - before):m.end() + after]}")
