# usage: edit.py FILE EDITS.py   (EDITS.py defines E = [(old, new), ...])
import sys, io
sys.stdout.reconfigure(encoding="utf-8")
f, e = sys.argv[1], sys.argv[2]
t = io.open(f, encoding="utf-8", newline="").read()
ns = {}
exec(io.open(e, encoding="utf-8").read(), ns)
miss = 0
for i, (a, b) in enumerate(ns["E"], 1):
    n = t.count(a)
    if n != 1:
        miss += 1
        print("PROBLEM edit", i, "found", n, "times:", a[:90].replace("\n", " "))
        continue
    t = t.replace(a, b)
io.open(f, "w", encoding="utf-8", newline="").write(t)
print(f.split("/")[-1], "edits", len(ns["E"]), "problems", miss, "words", len(t.split()))
