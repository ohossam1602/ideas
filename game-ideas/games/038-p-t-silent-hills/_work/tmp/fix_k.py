# What the Tokyo film shows, credited to the page that says it.
base = "D:/Omar Games/games/038-p-t-silent-hills/"
E = []
def r(f, old, new): E.append((f, old, new))

r("02-content.md", "the second one shows monsters and rooms that are not in P.T.",
  "the second one shows a monster and a school-like hallway that are not in P.T. (megabearsfan, update of 2014-09-23).")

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
