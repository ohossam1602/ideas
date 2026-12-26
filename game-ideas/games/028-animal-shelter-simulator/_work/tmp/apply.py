import io, os, sys
sys.stdout.reconfigure(encoding="utf-8")
base = sys.argv[1]
lines = io.open(sys.argv[2], encoding="utf-8").read().split("\n")
files = []; cur = None; mode = None; old = []; new = []
def push():
    if cur is not None and (old or new):
        cur[1].append(("\n".join(old), "\n".join(new)))
for l in lines:
    if l.startswith("@@@FILE "):
        cur = (l[8:].strip(), []); files.append(cur); old = []; new = []; mode = None
    elif l == "@@@OLD":
        push(); old = []; new = []; mode = "o"
    elif l == "@@@NEW":
        mode = "n"
    elif l == "@@@END":
        push(); old = []; new = []; mode = None
    elif mode == "o": old.append(l)
    elif mode == "n": new.append(l)
for name, edits in files:
    p = os.path.join(base, name)
    t = io.open(p, encoding="utf-8", newline="").read()
    bad = []
    for i, (o, n) in enumerate(edits):
        c = t.count(o)
        if c != 1:
            bad.append((i + 1, c, o[:80])); continue
        t = t.replace(o, n)
    if bad:
        print("NOT WRITTEN", name, bad)
    else:
        io.open(p, "w", encoding="utf-8", newline="").write(t)
        print("ok", name, len(edits))
