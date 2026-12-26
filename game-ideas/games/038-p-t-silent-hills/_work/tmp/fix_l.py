# Willingness to pay: only what the two forum posts really say. Loop 4 shows the face, not yet the figure.
base = "D:/Omar Games/games/038-p-t-silent-hills/"
E = []
def r(f, old, new): E.append((f, old, new))

r("03-progression-and-economy.md", "**What players would have paid:** in the forums read, five people said they would gladly pay for more short pieces of this kind; one named 5 dollars (Quarter to Three and AVForums, 2014).",
  "**What players would have paid:** two forum posts speak of it. One asks for more short pieces like P.T. and names 5 dollars each (Quarter to Three, April 2015); one would line up for a spin-off in the same style (AVForums, August 2014).")
r("03-progression-and-economy.md", "| Loop 4 | First clear sight of Lisa |", "| Loop 4 | First sight of Lisa's face, in the door gap |")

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
