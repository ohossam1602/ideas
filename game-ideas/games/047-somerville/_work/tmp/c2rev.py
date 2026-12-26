import json, sys, re
P = r"D:/Omar Games/games/047-somerville/_work/reviews/raw.jsonl"
R = [json.loads(l) for l in open(P, encoding="utf-8")]
by = {r["n"]: r for r in R}
def show(r, n=900, pat=None):
    t = " ".join(r["text"].split())
    if pat:
        m = re.search(pat, t, re.I)
        if m:
            a = max(0, m.start() - n // 2); t = ("..." if a else "") + t[a:a + n]
        else:
            t = t[:n]
    else:
        t = t[:n]
    print(f'{r["n"]} {r["date"]} {r["language"]} h={r["hours_total"]} helpful={r["helpful"]} ref={r.get("refunded")}: {t}')
if sys.argv[1] == "ids":
    pat = sys.argv[3] if len(sys.argv) > 3 else None
    for i in sys.argv[2].split(","):
        show(by[i], int(sys.argv[4]) if len(sys.argv) > 4 else 700, pat)
elif sys.argv[1] == "grep":
    kind = sys.argv[2]; pat = sys.argv[3]; before = sys.argv[4] if len(sys.argv) > 4 else "9999"
    hits = [r for r in R if (kind == "all" or r["kind"] == kind) and r["date"] < before and re.search(pat, r["text"], re.I)]
    print("hits:", len(hits), "of", sum(1 for r in R if kind == "all" or r["kind"] == kind))
    lim = int(sys.argv[5]) if len(sys.argv) > 5 else 15
    for r in hits[:lim]:
        show(r, 300, pat)
