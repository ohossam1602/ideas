import json, re, random
P = r"D:/Omar Games/games/047-somerville/_work/reviews/raw.jsonl"
R = [json.loads(l) for l in open(P, encoding="utf-8")]
def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", s.lower().replace("’", "'")).strip()
N = [(r, norm(r["text"])) for r in R]
quotes = []
for f, name in ((r"D:/Omar Games/games/047-somerville/08-what-players-liked.md", "08"), (r"D:/Omar Games/games/047-somerville/09-what-players-disliked.md", "09")):
    sec = ""
    for line in open(f, encoding="utf-8"):
        if line.startswith("### "): sec = line[4:].strip()
        if line.startswith("- **Players:**"):
            for q in re.findall(r'"([^"]{20,})"', line):
                quotes.append((name, sec, q))
random.seed(4711)
done = {"N204","P946","N114","N317","N441","P89","P462","N487"}
random.shuffle(quotes)
k = 0
for name, sec, q in quotes:
    nq = norm(q)
    hits = [r for r, t in N if nq and nq in t]
    if not hits or hits[0]["n"] in done: continue
    r = hits[0]
    t = " ".join(r["text"].split())
    i = norm(t).find(nq)
    j = t.lower().find(q.lower()[:25])
    a = max(0, j - 260) if j >= 0 else 0
    print(f"== {name} {sec} | quote: {q}\n   {r['n']} {r['kind']} {r['date']}: ...{t[a:a+620]}...")
    k += 1
    if k == 5: break
print("total quotes", len(quotes))
