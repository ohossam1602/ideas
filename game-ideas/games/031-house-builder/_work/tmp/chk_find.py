import json, sys, io, re
out = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
rows = [json.loads(l) for l in open(r"D:/Omar Games/games/031-house-builder/_work/reviews/raw.jsonl", encoding="utf-8")]
def norm(s):
    return re.sub(r"\s+", " ", s.lower().replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"'))
width = int(sys.argv[1])
for q in sys.argv[2:]:
    out.write("##### " + q + "\n")
    hits = 0
    for r in rows:
        if r["n"] == q or (not re.match(r"^[NP]\d+$", q) and norm(q) in norm(r["text"])):
            hits += 1
            t = r["text"]
            i = norm(t).find(norm(q))
            start = max(0, i - width // 2) if i >= 0 else 0
            out.write("%s %s helpful=%s hrs=%s total=%s lang=%s kind=%s refunded=%s\n" % (r["n"], r["date"], r["helpful"], r["hours_then"], r["hours_total"], r["language"], r["kind"], r["refunded"]))
            out.write(t[start:start + width].replace("\n", " ") + "\n")
            if hits >= 4:
                break
    if not hits:
        out.write("NOT FOUND\n")
out.flush()
