import re, sys, os
sys.stdout.reconfigure(encoding="utf-8")
B = r"D:/Omar Games/games/055-neighbours-from-hell/"
names = {n.split("-")[0]: n for n in os.listdir(B + "images") if n.endswith(".jpg")}
def ref(*nums):
    return ", ".join("`%s`" % names[n] for n in nums)
part1 = {1: ("111", "008"), 2: ("100", "108"), 3: ("109", "110", "027"), 6: ("107",), 7: ("106", "030"),
         8: ("010", "016"), 9: ("103", "105"), 10: ("112",), 11: ("017", "018"), 12: ("104", "019", "011"), 14: ("020", "007")}
part2 = {3: ("070", "075"), 4: ("071", "073"), 5: ("065", "066"), 6: ("037", "044"), 7: ("047", "048", "052", "057"),
         8: ("058", "059", "060"), 11: ("040", "042"), 12: ("077", "080"), 13: ("081", "082", "084"), 14: ("087", "038")}
p = B + "02-content.md"
text = open(p, encoding="utf-8", newline="").read()
lines = text.split("\n")
out, section, cur, done = [], None, None, []
for line in lines:
    if line.startswith("## 3. Part 1"): section = 1
    elif line.startswith("## 4. Part 2"): section = 2
    elif line.startswith("## 5."): section = None
    m = re.match(r"### (\d+)\. ", line)
    if m and section: cur = int(m.group(1))
    out.append(line)
    if section and cur and line.startswith("- **New:**"):
        table = part1 if section == 1 else part2
        if cur in table:
            out.append("- **Pictures:** " + ref(*table[cur]))
            done.append((section, cur))
        cur = None
new = "\n".join(out)
open(p, "w", encoding="utf-8", newline="").write(new)
print(len(done), done)

# menus and interface: add picture pointers to 07 and 04
def rep(name, old, new):
    q = B + name
    t = open(q, encoding="utf-8", newline="").read()
    if t.count(old) != 1:
        print("NOT", name, t.count(old), old[:60]); return
    open(q, "w", encoding="utf-8", newline="").write(t.replace(old, new)); print("ok", name)

rep("07-controls-and-interface.md", "**\"Restart\" is two clicks away.**",
    "Other screens of part 1 in the pictures: title menu `%s`, episode list with statuettes `%s`, prize screen `%s`, episode title card `%s`, station logo `%s`, start screen `%s`.\n\n**\"Restart\" is two clicks away.**"
    % (names["097"], names["098"], names["099"], names["100"], names["101"], names["102"]))
rep("07-controls-and-interface.md", "- Hover text for each object and item.",
    "- Hover text for each object and item (`%s`)." % names["110"])
rep("04-art-and-look.md", "The menu of part 1 is an open TV magazine (`007-pause-menu-as-tv-magazine.jpg`), and that is the best idea of all of them. Details in 07.",
    "The menu of part 1 is an open TV magazine (`007-pause-menu-as-tv-magazine.jpg`), and that is the best idea of all of them. The show frame also appears in the title menu (`%s`), the station logo (`%s`) and the cinema start screen (`%s`). Details in 07."
    % (names["097"], names["101"], names["102"]))
