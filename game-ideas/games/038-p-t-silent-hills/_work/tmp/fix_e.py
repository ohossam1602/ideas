# Two story facts made exact.
base = "D:/Omar Games/games/038-p-t-silent-hills/"
E = []
def r(f, old, new): E.append((f, old, new))

r("05-story-and-characters.md", "Two other families died the same way, always by the father's hand.", "Two other families had died in much the same way, always by the father's hand.")
r("05-story-and-characters.md", "| What is 204863? | Kojima's birthday, 24 August 1963 | the number fits; not confirmed by him in any page read |",
  "| What is 204863? | Kojima's birthday, 24 August 1963, with two digits swapped (TV Tropes); also a place in the Bermuda Triangle (TV Tropes) | fan reading; not confirmed by him in any page read |")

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
