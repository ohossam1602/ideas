import json, re, sys
rows = [json.loads(l) for l in open("D:/Omar Games/games/051-among-the-sleep/_work/reviews/raw.jsonl", encoding="utf-8")]
kinds = sys.argv[1]
rx = re.compile(sys.argv[2], re.I)
w = int(sys.argv[3]) if len(sys.argv) > 3 else 110
for r in rows:
    if not r.get("n") or r["n"][0] not in kinds:
        continue
    t = re.sub(r"\s+", " ", r.get("text") or "")
    m = rx.search(t)
    if m:
        i, j = max(0, m.start() - w), m.end() + w
        print(f"{r['n']} {r['date']} h={r['helpful']} {r['language'][:3]}: {t[i:j]}")
