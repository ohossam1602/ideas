# Search helper for the collected reviews of game 035 (reads only raw.jsonl).
# rev.py find "regex" [context] [max]   -> places in the reviews
# rev.py count "name=regex" ...          -> number of reviews with a hit, per kind
# rev.py show N32 P914 ...               -> whole text of single reviews
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
P = "D:/Omar Games/games/035-outlast/_work/reviews/raw.jsonl"
R = []
for line in open(P, encoding="utf-8"):
    try:
        r = json.loads(line)
    except ValueError:
        continue
    if r.get("text"):
        R.append(r)
cmd = sys.argv[1]
if cmd == "find":
    rx = re.compile(sys.argv[2], re.I)
    ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 120
    mx = int(sys.argv[4]) if len(sys.argv) > 4 else 40
    n = 0
    for r in R:
        ms = list(rx.finditer(r["text"]))
        if not ms:
            continue
        n += 1
        if n <= mx:
            m = ms[0]
            t = r["text"][max(0, m.start() - ctx):m.end() + ctx].replace("\n", " ")
            print(f"{r['n']} | {r['date']} | {r['hours_then']} h | {r['language']} | {r['helpful']} helpful | hits {len(ms)}: ...{t}...")
    print("reviews with a hit:", n)
elif cmd == "count":
    for a in sys.argv[2:]:
        name, rx = a.split("=", 1)
        c = re.compile(rx, re.I)
        neg = sum(1 for r in R if r["kind"] == "negative" and c.search(r["text"]))
        pos = sum(1 for r in R if r["kind"] == "positive" and c.search(r["text"]))
        print(f"{name}: {neg} negative, {pos} positive, {neg + pos} together")
elif cmd == "show":
    for r in R:
        if r["n"] in sys.argv[2:]:
            print(f"=== {r['n']} | {r['date']} | {r['hours_then']} h | {r['language']} | {r['helpful']} helpful\n{r['text']}\n")
