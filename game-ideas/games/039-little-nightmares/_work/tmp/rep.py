# usage: rep.py FILE EDITS.json   edits = [[old,new],...] ; every old must occur exactly once
import json, sys, os
p, e = sys.argv[1], sys.argv[2]
t = open(p, encoding="utf-8").read()
bad = 0
for old, new in json.load(open(e, encoding="utf-8")):
    n = t.count(old)
    if n != 1:
        print("COUNT", n, ":", old[:90]); bad += 1; continue
    t = t.replace(old, new)
tmp = p + ".tmp"
open(tmp, "w", encoding="utf-8", newline="\n").write(t); os.replace(tmp, p)
print("done, problems:", bad)
