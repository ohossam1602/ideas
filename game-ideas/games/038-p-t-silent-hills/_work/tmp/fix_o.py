# The one-location wish is reported by Junji Ito, not said by del Toro himself.
base = "D:/Omar Games/games/038-p-t-silent-hills/"
E = []
def r(f, old, new): E.append((f, old, new))

r("05-story-and-characters.md", "| Del Toro speaks of \"hundreds upon hundreds of designs\"; he wanted one main place and the horror close to the player's face | Game Informer, 2020-10-14 |",
  "| Del Toro speaks of \"hundreds upon hundreds of designs\"; Ito recalled in 2019 that del Toro wanted the game in one location, with the horror in the player's face | Game Informer, 2020-10-14 |")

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
