import json, re, sys
pat = re.compile(sys.argv[1], re.I); w = int(sys.argv[2]) if len(sys.argv) > 2 else 170
neg = pos = 0
for l in open("reviews/raw.jsonl", encoding="utf-8"):
    r = json.loads(l); t = " ".join(r["text"].split())
    ms = list(pat.finditer(t))
    if not ms: continue
    if r["kind"].startswith("n"): neg += 1
    else: pos += 1
    m = ms[0]
    print(r["n"], r["language"][:4], "h%s" % r["helpful"], "|", t[max(0, m.start()-w):m.end()+w])
print("NEG", neg, "POS", pos)
