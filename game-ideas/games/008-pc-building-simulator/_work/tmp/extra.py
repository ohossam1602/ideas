import json, re, sys, random
sys.stdout.reconfigure(encoding='utf-8')
rows = [json.loads(l) for l in open(r'D:\Omar Games\games\008-pc-building-simulator\_work\reviews\raw.jsonl', encoding='utf-8') if l.strip()]
rows = [r for r in rows if r.get('n') and (r.get('text') or '').strip()]
random.seed(11)
a = re.compile(sys.argv[1], re.I)
b = re.compile(sys.argv[2], re.I)
kind, k = sys.argv[3], int(sys.argv[4])
hits = [r for r in rows if r['n'][0] == kind and not a.search(r['text']) and b.search(r['text'])]
print(len(hits), 'further hits')
for r in random.sample(hits, min(k, len(hits))):
    t = re.sub(r'\s+', ' ', r['text'])
    m = b.search(t) or re.search('.', t)
    print(f"{r['n']}: {t[max(0, m.start() - 80):m.end() + 80]}")
