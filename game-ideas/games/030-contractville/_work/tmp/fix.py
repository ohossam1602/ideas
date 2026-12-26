import json, sys, io
sys.stdout.reconfigure(encoding="utf-8")
base = sys.argv[1]
data = json.load(open(sys.argv[2], encoding="utf-8"))
bad = 0
for fn, pairs in data.items():
    p = base + "/" + fn
    s = open(p, encoding="utf-8", newline="").read()
    for old, new in pairs:
        c = s.count(old)
        if c != 1:
            print("PROBLEM", fn, c, old[:70]); bad += 1; continue
        s = s.replace(old, new)
    open(p, "w", encoding="utf-8", newline="").write(s)
print("problems:", bad)
