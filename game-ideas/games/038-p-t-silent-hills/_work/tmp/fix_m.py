# Holding times marked as from the port; no claim about what most players think of walking speed.
base = "D:/Omar Games/games/038-p-t-silent-hills/"
E = []
def r(f, old, new): E.append((f, old, new))

r("07-controls-and-interface.md", "hold up to 34 seconds at the hole in the wall | the main action |", "hold up to 34 seconds at the hole in the wall (times from the port) | the main action |")
r("07-controls-and-interface.md", "Walking is slow and even; most players find it fitting. A blogger praised the footsteps and the light swaying because it feels like really walking (2014-09-01).",
  "Walking is slow and even; no complaint about the speed was found in the reviews and posts searched. A blogger praised the footsteps and the light swaying because it feels like really walking (2014-09-01).")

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
