import json, re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
rows = {r["n"]: r for r in (json.loads(l) for l in open(r"D:\Omar Games\games\050-white-shadows\_work\reviews\raw.jsonl", encoding="utf-8") if l.strip())}
pat = re.compile(sys.argv[1], re.I); w = int(sys.argv[2])
for n in sys.argv[3:]:
    t = rows[n]["text"].replace("\n", " ")
    m = pat.search(t)
    a = max(0, m.start() - w) if m else 0
    print("[%s %sh] %s" % (n, rows[n]["hours_then"], t[a:(m.end() + w) if m else 2 * w]))
