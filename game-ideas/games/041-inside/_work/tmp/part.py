"""Print a saved Wikipedia page up to its references, without award tables: part.py FILE [HEADINGS_TO_SKIP,...]"""
import sys, re
t = open(sys.argv[1], encoding="utf-8").read().split("\n")
skip = set(s for s in (sys.argv[2].split(",") if len(sys.argv) > 2 else []) if s)
out, off = [], False
for l in t:
    if re.match(r"## (References|Notes|External links|See also)", l): break
    if l.startswith("#"):
        off = l.strip("# ").strip() in skip
    if not off and l.strip(): out.append(l)
print("\n".join(out))
