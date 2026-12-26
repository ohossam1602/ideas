# prints whole reviews by number, or searches: rv.py show P1 N2 ... | rv.py find "regex" [width]
import json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
base = 'D:/Omar Games/games/049-gylt/_work/reviews/raw.jsonl'
R = {}
for l in open(base, encoding='utf-8', errors='replace'):
    try: r = json.loads(l)
    except ValueError: continue
    if r.get('n'): R[r['n']] = r
if sys.argv[1] == 'show':
    for k in sys.argv[2:]:
        r = R[k]; print(f"##### {k} {r['language']} {r['date']} {r['hours_then']}h helpful {r.get('helpful')}\n{r['text']}\n")
else:
    rx = re.compile(sys.argv[2], re.I); w = int(sys.argv[3]) if len(sys.argv) > 3 else 160
    n = 0
    for k, r in R.items():
        hits = list(rx.finditer(r['text']))
        if hits:
            n += 1
            m = hits[0]; t = r['text']
            print(f"{k} ({len(hits)}) ...{t[max(0,m.start()-w):m.end()+w]!r}")
    print('reviews with a hit:', n)
