# exact, unique replacements in one file of game 010; spec = JSON list of [old, new]
import sys, json
sys.stdout.reconfigure(encoding="utf-8")
p, spec = sys.argv[1], sys.argv[2]
assert "010-lawn-mowing-simulator" in p.replace("\\", "/")
t = open(p, encoding="utf-8").read()
pairs = json.load(open(spec, encoding="utf-8"))
bad = [(t.count(a), a[:110]) for a, b in pairs if t.count(a) != 1]
if bad:
    print("NOT CHANGED", p)
    for x in bad: print("  ", x)
    sys.exit(1)
for a, b in pairs: t = t.replace(a, b)
open(p, "w", encoding="utf-8", newline="\n").write(t)
print("ok", len(t.split()))
