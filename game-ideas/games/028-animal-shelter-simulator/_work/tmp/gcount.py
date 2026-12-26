import io, re, sys
sys.stdout.reconfigure(encoding="utf-8")
L = io.open(sys.argv[1], encoding="utf-8").read().split("\n")
heads = ["Base Game Achievements: Part One","Base Game Achievements: Part Two","Base Game Achievements: Part Three",
         "Horse Shelter Achievements","Puppies & Kittens Achievements","Vet Clinic Achievements"]
start = 103
end = next(i for i,l in enumerate(L) if re.match(r"^\d+ Comments", l))
sec = None; blocks = {}; cur = []
def flush():
    global cur
    if sec and len(cur) >= 2 and len(cur[0]) < 90 and not cur[0].startswith(("This ", "Something to note")):
        blocks.setdefault(sec, []).append(cur[0])
    cur = []
for l in L[start:end]:
    s = l.strip()
    if s in heads:
        flush(); sec = s; continue
    if not s: flush()
    else: cur.append(s)
flush()
for h in heads:
    b = blocks.get(h, [])
    print(h, len(b), "|", "; ".join(x[:28] for x in b) if h not in heads[:3] else "")
print("base total", sum(len(blocks.get(h, [])) for h in heads[:3]), "all", sum(map(len, blocks.values())))
