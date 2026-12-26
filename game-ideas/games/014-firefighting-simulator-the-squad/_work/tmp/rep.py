# Exact replacements: python -I -X utf8 rep.py pairs.py
# pairs.py defines FILE (path) and PAIRS = [(old, new), ...]
import runpy, sys

d = runpy.run_path(sys.argv[1])
path = d["FILE"]
s = open(path, encoding="utf-8").read()
bad = 0
for old, new in d["PAIRS"]:
    n = s.count(old)
    if n != 1:
        bad += 1
        print("PROBLEM count", n, "::", old[:90])
        continue
    s = s.replace(old, new)
open(path, "w", encoding="utf-8", newline="\n").write(s)
print(len(d["PAIRS"]) - bad, "of", len(d["PAIRS"]), "replaced in", path.split("/")[-1])
