# Counts of reviews that name P.T., now taken from the full texts, and one more player point.
base = "D:/Omar Games/games/038-p-t-silent-hills/"
E = []
def r(f, old, new): E.append((f, old, new))

r("08-what-players-liked.md", "- **What:** players of later horror games compare them with P.T.: its dread, how little it told and how short it was.\n- **How often:** 146 of 1,992 Steam reviews of Visage and 30 of 1,433 of MADiSON name P.T. (word search, 2026-12-25; not all of them praise it; the 98 English passages were read).",
  "- **What:** players of later horror games compare them with P.T.: its dread, its everyday home, how little it told, how short it was, and that being caught did not end in a game over screen.\n- **How often:** 222 of 1,996 Steam reviews of Visage and 41 of 1,464 of MADiSON name P.T. (word search of the full texts, 2026-12-25; not all of them praise it; the passages in the 152 English ones were read).")
r("08-what-players-liked.md", "| \"P.T. worked because we knew nothing.\" (October 2018)", "| \"P.T. worked because we knew nothing.\" (October 2018) | On being caught it is \"not just a game over screen\" (October 2018)")
r("10-similar-games.md", "Read for this: the English passages that name P.T. in the Steam reviews collected for the manuals 043 and 044. By a word search for \"P.T.\", \"PT\", \"playable teaser\" and \"Silent Hills\", 146 of 1,992 reviews of Visage name it (109 happy, 37 unhappy) and 30 of 1,433 reviews of MADiSON (23 happy, 7 unhappy); 98 of these 176 are English.",
  "Read for this: the English passages that name P.T. in the Steam reviews collected for the manuals 043 and 044. By a word search of the full texts for \"P.T.\", \"PT\", \"playable teaser\" and \"Silent Hills\", 222 of 1,996 reviews of Visage name it (157 happy, 65 unhappy) and 41 of 1,464 reviews of MADiSON (32 happy, 9 unhappy); 152 of these 263 are English.")
r("12-sources.md", "| 146 of 1,992 Visage and 30 of 1,433 MADiSON reviews name P.T. (word search for \"P.T.\", \"PT\", \"playable teaser\", \"Silent Hills\"); **the passages of the 98 English ones read** | 08, 10 |",
  "| 222 of 1,996 Visage and 41 of 1,464 MADiSON reviews name P.T. (word search of the full texts for \"P.T.\", \"PT\", \"playable teaser\", \"Silent Hills\"); **the passages about P.T. in the 152 English ones read** | 08, 09, 10 |")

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
