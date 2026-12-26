import re, os, sys
sys.stdout.reconfigure(encoding="utf-8")
B = r"D:/Omar Games/games/055-neighbours-from-hell/"
names = {n.split("-")[0]: n for n in os.listdir(B + "images") if n.endswith(".jpg")}
add = {3: ("070", "075"), 6: ("037", "044"), 8: ("058", "059", "060"), 12: ("077", "080"), 13: ("081", "082", "084")}
p = B + "02-content.md"
lines = open(p, encoding="utf-8", newline="").read().split("\n")
start = next(i for i, l in enumerate(lines) if l.startswith("## 4. Part 2"))
for num, pics in add.items():
    i = next(k for k in range(start, len(lines)) if lines[k].startswith("### %d. " % num))
    j = i + 1
    while j < len(lines) and not lines[j].startswith("##"):
        j += 1
    k = j - 1
    while lines[k].strip() == "":
        k -= 1
    if any(l.startswith("- **Pictures:**") for l in lines[i:j]):
        print("already", num); continue
    lines.insert(k + 1, "- **Pictures:** " + ", ".join("`%s`" % names[n] for n in pics))
    print("added", num)
open(p, "w", encoding="utf-8", newline="").write("\n".join(lines))
