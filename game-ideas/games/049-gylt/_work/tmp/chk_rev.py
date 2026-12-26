import sys, json, re
rows = [json.loads(l) for l in open(sys.argv[1], encoding='utf-8')]
idx = {}
for r in rows:
    k = r['kind'][0].upper()
    idx[str(r["n"])] = r
for key in sys.argv[2:]:
    r = idx.get(key)
    if not r:
        print(key, "NOT THERE"); continue
    t = re.sub(r'\s+', ' ', r['text'])
    print(f"=== {key} [{r['language']}, {r['hours_then']}h, refunded={r['refunded']}] len={len(t)}: {t[:700]}")
