# usage: rev.py find REGEX [neg|pos] [max] [width]   |  rev.py show N12 P5 ...  |  rev.py count REGEX
import sys, re, json, pathlib
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
p = pathlib.Path(r"D:/Omar Games/games/036-amnesia-the-dark-descent/_work/reviews/raw.jsonl")
R = [json.loads(x) for x in p.read_text("utf-8", "replace").splitlines()]
R = [r for r in R if r.get("n")]
cmd = sys.argv[1]
if cmd == "keys":
    print(R[0].keys()); print({k: (v if k != "text" else v[:80]) for k, v in R[0].items()})
elif cmd == "show":
    for r in R:
        if r["n"] in sys.argv[2:]:
            print("#####", {k: v for k, v in r.items() if k not in ("text",)}, "\n", r["text"], "\n")
elif cmd == "count":
    for rx in sys.argv[2:]:
        c = {"N": 0, "P": 0}
        for r in R:
            if re.search(rx, r["text"] or "", re.I):
                c[r["n"][0]] += 1
        print(f"{rx[:110]}: negative {c['N']}, positive {c['P']}")
else:
    rx = sys.argv[2]; side = sys.argv[3] if len(sys.argv) > 3 else "all"; mx = int(sys.argv[4]) if len(sys.argv) > 4 else 30; w = int(sys.argv[5]) if len(sys.argv) > 5 else 120
    n = 0
    for r in R:
        if side == "neg" and r["n"][0] != "N" or side == "pos" and r["n"][0] != "P":
            continue
        t = re.sub(r"\s+", " ", r["text"] or "")
        m = re.search(rx, t, re.I)
        if m:
            n += 1
            if n <= mx:
                print(f"{r['n']} [{r.get('date', r.get('created', ''))}|h{r.get('helpful', r.get('votes_up', ''))}|{r.get('lang', r.get('language', ''))}] ..{t[max(0, m.start()-w):m.end()+w]}..")
    print("hits:", n)
