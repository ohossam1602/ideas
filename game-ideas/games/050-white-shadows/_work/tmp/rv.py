import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
P = r"D:\Omar Games\games\050-white-shadows\_work\reviews\raw.jsonl"
rows = [json.loads(l) for l in open(P, encoding="utf-8") if l.strip()]
if sys.argv[1] == "dev":
    for r in rows:
        if r.get("developer_answer"):
            print("[%s %s %s] %s\n   DEV: %s\n" % (r["n"], r["date"], r["language"], r["text"][:300], r["developer_answer"]))
elif sys.argv[1] == "count":
    import re
    pat = re.compile(sys.argv[2], re.I)
    for k in ("negative", "positive"):
        s = [r for r in rows if r["kind"] == k]
        print(k, sum(1 for r in s if pat.search(r["text"])), "of", len(s))
elif sys.argv[1] == "grep":
    import re
    pat = re.compile(sys.argv[2], re.I); w = int(sys.argv[3]) if len(sys.argv) > 3 else 160
    for r in rows:
        for m in list(pat.finditer(r["text"]))[:2]:
            a = max(0, m.start() - w); print("[%s %s] ...%s..." % (r["n"], r["language"], r["text"][a:m.end() + w].replace("\n", " ")))
else:
    want = set(sys.argv[1:])
    for r in rows:
        if r["n"] in want:
            print("[%s | %s | %s h | %s | helpful %s]\n%s\n" % (r["n"], r["date"], r["hours_then"], r["language"], r["helpful"], r["text"]))
