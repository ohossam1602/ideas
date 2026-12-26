import sys, json, io
# usage: fix.py FILE PAIRS.json   (list of [old, new]; every old must occur exactly once)
path, pj = sys.argv[1], sys.argv[2]
s = open(path, encoding="utf-8").read()
pairs = json.load(open(pj, encoding="utf-8"))
for old, new in pairs:
    c = s.count(old)
    if c != 1:
        print("SKIP count=%d: %s" % (c, old[:70]))
        continue
    s = s.replace(old, new)
open(path, "w", encoding="utf-8", newline="\n").write(s)
print("words", len(s.split()))
