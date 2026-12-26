import json, sys, re, statistics, datetime
sys_reconf = __import__("sys").stdout.reconfigure(encoding="utf-8", errors="replace")
p = r"D:\Omar Games\games\058-thief-simulator\_work\reviews\raw.jsonl"
rows = [json.loads(l) for l in open(p, encoding="utf-8")]
def month(r):
    d = r.get("date")
    if isinstance(d, (int, float)):
        return datetime.datetime.fromtimestamp(d, datetime.timezone.utc).strftime("%Y-%m")
    return str(d)[:7]
mode = sys.argv[1]
if mode == "stats":
    print(rows[0].keys())
    for kind in sorted(set(r["kind"] for r in rows)):
        rs = [r for r in rows if r["kind"] == kind and len(r["text"].split()) >= 1]
        h = [r["hours_then"] for r in rs if r["hours_then"] is not None]
        print(kind, "rows", len(rs), "median h", round(statistics.median(h), 2),
              "under1", sum(x < 1 for x in h), "under2", sum(x < 2 for x in h), "under5", sum(x < 5 for x in h),
              "over20", sum(x >= 20 for x in h), "refunded", sum(1 for r in rs if r.get("refunded")))
        ref = [r["hours_then"] for r in rs if r.get("refunded")]
        if ref:
            print("  refunded median h", round(statistics.median(ref), 2))
elif mode == "month":
    m = sys.argv[2]
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 220
    rs = [r for r in rows if month(r) == m and r["kind"].startswith("neg")]
    print(m, "negatives in sample:", len(rs))
    for r in sorted(rs, key=lambda r: -(r.get("helpful") or 0))[:40]:
        t = " ".join(r["text"].split())
        print(r["n"], r.get("helpful"), r.get("language"), t[:n])
elif mode == "find":
    pat = re.compile(sys.argv[2], re.I)
    kind = sys.argv[3] if len(sys.argv) > 3 else "neg"
    width = int(sys.argv[4]) if len(sys.argv) > 4 else 100
    rs = [r for r in rows if r["kind"].startswith(kind) and pat.search(r["text"])]
    print("matches", len(rs))
    for r in sorted(rs, key=lambda r: -(r.get("helpful") or 0))[:14]:
        t = " ".join(r["text"].split())
        i = pat.search(t)
        s = max(0, i.start() - width) if i else 0
        print(r["n"], month(r), r.get("helpful"), r.get("language"), round(r.get("hours_then") or 0, 1), "|", t[s:s + 2 * width])
elif mode == "get":
    want = sys.argv[2].split(",")
    for r in rows:
        if r["n"] in want:
            print(r["n"], month(r), r.get("helpful"), r.get("language"), r.get("hours_then"), "|", " ".join(r["text"].split())[:900])
