import sys, json, re, io
sys.stdout.reconfigure(encoding="utf-8")
pat = re.compile(sys.argv[2], re.I)
w = int(sys.argv[3]) if len(sys.argv) > 3 else 220
n = 0
for line in open(sys.argv[1], encoding="utf-8"):
    r = json.loads(line)
    t = r.get("text") or r.get("review") or ""
    hits = [m.start() for m in pat.finditer(t)]
    if not hits: continue
    n += 1
    last = -9999
    out = []
    for h in hits:
        if h - last < w: continue
        out.append(t[max(0, h-w):h+w].replace("\n", " "))
        last = h
    print(f"[{r.get('n')}] {r.get('lang','')} {r.get('hours','')} :: " + " ... ".join(out[:4]))
print("reviews with hits:", n)
