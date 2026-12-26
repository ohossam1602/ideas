import json, sys, re, random
P = r"D:/Omar Games/games/024-slime-rancher/_work/reviews/raw.jsonl"
R = [json.loads(l) for l in open(P, encoding="utf-8") if l.strip()]
by = {r["n"]: r for r in R}
def show(n, lim=600, key=None):
    r = by.get(n)
    if not r:
        print(n, "NOT FOUND"); return
    t = r["text"].replace("\n", " / ")
    if key:
        m = re.search(key, t, re.I)
        if m:
            s = max(0, m.start()-200); t = t[s:s+lim]
    else:
        t = t[:lim]
    print(f'== {n} {r["date"]} h={r.get("hours_total")} helpful={r.get("helpful")} ref={r.get("refunded")} lang={r.get("language")}: {t}')
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "show":
        lim = int(sys.argv[2])
        for n in sys.argv[3:]:
            show(n, lim)
    elif mode == "key":
        lim = int(sys.argv[2]); key = sys.argv[3]
        for n in sys.argv[4:]:
            show(n, lim, key)
