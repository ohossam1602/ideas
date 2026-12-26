# Cockroaches joined end to end (not back to back), opening door and light, port marks, trailer lengths.
base = "D:/Omar Games/games/038-p-t-silent-hills/"
E = []
def r(f, old, new): E.append((f, old, new))

r("01-gameplay.md", "two cockroaches joined back to back crawl past your face, a door opens a hand's width with light behind it (`006`)",
  "two cockroaches joined end to end crawl past your face; the door ahead is left standing ajar (port) (`006`)")
r("02-content.md", "| Normal brown ones; two joined back to back in the first scene |", "| Normal brown ones; two joined end to end in the first scene |")
r("02-content.md", "| **Start** | Dark concrete, white light behind the door |", "| **Start** | Dark concrete, one neon tube over the door |")
r("02-content.md", "| 11 m to the exit; windows with bars on the left |", "| 11 m to the exit (port); windows with bars on the left |")
r("02-content.md", "**Gamescom trailer** (44 seconds) and **Tokyo Game Show 2014 film** (1:45): the second one shows monsters and rooms that are not in P.T.",
  "**Gamescom trailer** and **Tokyo Game Show 2014 film** (their sound lasts 0:44 and 1:45 in a fan rip; silenthillmemories.net): the second one shows monsters and rooms that are not in P.T.")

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
