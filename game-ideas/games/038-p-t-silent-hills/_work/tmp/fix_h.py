# Press statements on influence credited to the pages that really make them.
base = "D:/Omar Games/games/038-p-t-silent-hills/"
E = []
def r(f, old, new): E.append((f, old, new))

r("08-what-players-liked.md", "Den of Geek (2019), NME and the BFI see its traces in Resident Evil 7, Resident Evil Village, Visage and Layers of Fear. Wikipedia lists prizes and followers.",
  "NME (2022-05-19) finds its marks in Layers of Fear, Visage and House Beneviento of Resident Evil Village, and the BFI (2024-08-12) calls that house an obvious homage. Wikipedia says P.T. is cited as an inspiration for Layers of Fear, Resident Evil 7 and Visage, and lists prizes.")

files = {}
for f, old, new in E:
    if f not in files:
        files[f] = open(base + f, encoding="utf-8", newline="").read()
    t = files[f]
    n = t.count(old)
    if n != 1:
        print("MISSING" if n == 0 else "TWICE(%d)" % n, f, "::", old[:90])
        continue
    files[f] = t.replace(old, new)
for f, t in files.items():
    open(base + f, "w", encoding="utf-8", newline="").write(t)
print(len(E), "replacements planned,", len(files), "files written")
