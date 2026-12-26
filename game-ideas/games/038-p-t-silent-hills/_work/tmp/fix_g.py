# Opening picture described as seen; opening door marked as from the port.
base = "D:/Omar Games/games/038-p-t-silent-hills/"
E = []
def r(f, old, new): E.append((f, old, new))

r("images/index.md", "The very first view: you lie on a concrete floor, two cockroaches next to your face, a door opens and a line of light falls in.",
  "The very first view: you lie on a concrete floor, two joined cockroaches next to your face, the door and the lamp over it seen at a tilt.")
r("images/index.md", "tilted camera and one line of light say", "tilted camera and one lit door say")
r("02-content.md", "two joined cockroaches; door opens a gap |", "two joined cockroaches; the door is left standing ajar (port) |")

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
