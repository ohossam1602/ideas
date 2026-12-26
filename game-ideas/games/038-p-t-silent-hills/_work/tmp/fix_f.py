# Art file: claims made no stronger than what was measured or seen.
base = "D:/Omar Games/games/038-p-t-silent-hills/"
E = []
def r(f, old, new): E.append((f, old, new))

r("04-art-and-look.md", "4. More than half of nearly every picture is almost black; one or two small lamps do all the work.", "4. In most pictures more than half is almost black (section 4); one or two small lamps do all the work.")
r("04-art-and-look.md", "except the sweets, the teddy bear and the skin of the banana.", "except small things: the sweets, the teddy bear, the banana skin and the blue X on the wedding photo (`042-gouge-it-out-photo.jpg`).")
r("04-art-and-look.md", "- **Screenshots** come out in 1920 x 1080; the inner resolution was not found.", "- **Inner resolution** on PS4: not found.")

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
