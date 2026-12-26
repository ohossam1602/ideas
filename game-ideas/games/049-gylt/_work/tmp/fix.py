# usage: fix.py edits.json   -- edits = [[file, old, new, count]]
import json, sys
base = "D:/Omar Games/games/049-gylt/"
edits = json.load(open(sys.argv[1], encoding="utf-8"))
texts, bad = {}, 0
for f, old, new, *c in edits:
    if f not in texts: texts[f] = open(base + f, encoding="utf-8", newline="").read()
    n = texts[f].count(old)
    want = c[0] if c else 1
    if n != want:
        print("NOT APPLIED", f, repr(old[:70]), "found", n, "wanted", want); bad += 1; continue
    texts[f] = texts[f].replace(old, new)
for f, t in texts.items():
    open(base + f, "w", encoding="utf-8", newline="").write(t)
print("edits:", len(edits) - bad, "applied,", bad, "failed")
