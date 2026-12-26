# Say that the counts are from a collected sample, not from all players.
base = "D:/Omar Games/games/038-p-t-silent-hills/"
E = []
def r(f, old, new): E.append((f, old, new))

r("10-similar-games.md", "222 of 1,996 reviews of Visage name it (157 happy, 65 unhappy) and 41 of 1,464 reviews of MADiSON (32 happy, 9 unhappy); 152 of these 263 are English.",
  "222 of the 1,996 collected reviews of Visage name it (157 happy, 65 unhappy) and 41 of the 1,464 of MADiSON (32 happy, 9 unhappy); 152 of these 263 are English. The collection takes happy and unhappy reviews apart, so these are counts and not shares of all players.")
r("08-what-players-liked.md", "222 of 1,996 Steam reviews of Visage and 41 of 1,464 of MADiSON name P.T.", "222 of 1,996 collected Steam reviews of Visage and 41 of 1,464 of MADiSON name P.T.")
r("12-sources.md", "222 of 1,996 Visage and 41 of 1,464 MADiSON reviews name P.T.", "222 of 1,996 collected Visage and 41 of 1,464 collected MADiSON reviews name P.T.")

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
