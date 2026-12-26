import json, re, sys, random
sys.stdout.reconfigure(encoding='utf-8')
rows = [json.loads(l) for l in open(r'D:\Omar Games\games\008-pc-building-simulator\_work\reviews\raw.jsonl', encoding='utf-8') if l.strip()]
rows = [r for r in rows if r.get('n') and (r.get('text') or '').strip()]
ns = {}
exec(open('counts.py', encoding='utf-8').read().split('for name, pat')[0], ns)
pp = ns['pats']
ns = {}
exec(open('counts2b.py', encoding='utf-8').read().split('for name, pat')[0], ns)
pn = ns['pats']
todo = [('P', n, pp[n]) for n in sys.argv[1].split(',')] + [('N', n, pn[n]) for n in sys.argv[2].split(',')]
random.seed(2026)
for side, name, pat in todo:
    rx = re.compile(pat, re.I)
    hits = [r for r in rows if r['n'][0] == side and rx.search(r['text'])]
    print(f'== {name} {side} hits={len(hits)}')
    for r in random.sample(hits, min(12, len(hits))):
        t = re.sub(r'\s+', ' ', r['text'])
        m = rx.search(t) or re.search('.', t)
        print(f"{r['n']}: {t[max(0, m.start() - 55):m.end() + 75]}")
