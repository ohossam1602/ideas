import json, re, sys, glob, os
base = "D:/Omar Games/games/061-octodad-dadliest-catch/_work"
revs = [json.loads(l) for l in open(base + "/reviews/raw.jsonl", encoding="utf-8") if l.strip()]
def show(n, keys=None, width=300):
    for r in revs:
        if r["n"] == n:
            t = r["text"]
            if keys:
                for m in list(re.finditer(keys, t, re.I))[:3]:
                    print(n, r["date"], r["helpful"], "|", t[max(0, m.start()-width):m.end()+width].replace("\n", " "))
            else:
                print(n, r["date"], r["helpful"], "|", t[:width*2].replace("\n", " "))
def rsearch(pat, limit=8, width=150, kind=None):
    c = 0
    for r in revs:
        if kind and r["kind"] != kind: continue
        m = re.search(pat, r["text"], re.I)
        if m:
            c += 1
            if c <= limit:
                t = r["text"]
                print(r["n"], r["date"], r["helpful"], "|", t[max(0, m.start()-width):m.end()+width].replace("\n", " "))
    print("  total reviews matching", pat, ":", c)
def psearch(pat, glob_="pages/*.txt", limit=6, width=150):
    c = 0
    for f in sorted(glob.glob(base + "/" + glob_)):
        txt = open(f, encoding="utf-8", errors="replace").read()
        for m in re.finditer(pat, txt, re.I):
            c += 1
            if c <= limit:
                print(os.path.basename(f)[:50], "|", txt[max(0, m.start()-width):m.end()+width].replace("\n", " "))
    print("  total page matches", pat, ":", c)
