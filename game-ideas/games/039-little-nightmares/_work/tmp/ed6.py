import os, sys, re
sys.stdout.reconfigure(encoding="utf-8")
D = r"D:\Omar Games\games\039-little-nightmares"

def rep(f, pairs):
    p = os.path.join(D, f)
    t = open(p, encoding="utf-8").read()
    bad = 0
    for old, new in pairs:
        n = t.count(old)
        if n != 1:
            print(f, "COUNT", n, old[:90]); bad += 1; continue
        t = t.replace(old, new)
    open(p + ".tmp", "w", encoding="utf-8", newline="\n").write(t)
    os.replace(p + ".tmp", p)
    print(f, "problems", bad)

rep("01-gameplay.md", [("- **No points, no money, no levels, no map, no list of tasks.**", "- **No points, no money, no levels, no map, no list of tasks.** One player only; no multiplayer of any kind.")])

rep("02-content.md", [
 ("Percentages: Steam, 25 December 2026, share of all owners. The ship is climbed from bottom to top, and the masters get higher in rank with every deck.",
  "Percentages: Steam, 25 December 2026, share of all owners. The ship is climbed from bottom to top, and the masters get higher in rank with every deck. Every chapter is laid out the same way: one line of rooms, mostly sideways and upward, with small side rooms for the collectibles. The goal of a chapter is never stated on screen; the goals below are read from the walkthroughs."),
 ("**Place:** wet lower deck. Pipes, iron walls, wooden boards, cages, a school-like order of beds, wash rooms and lockers for children. Nearly black, blue-grey light.",
  "**Place:** wet lower deck. Pipes, iron walls, wooden boards, cages, a school-like order of beds, wash rooms and lockers for children. Nearly black, blue-grey light.\n\n**Goal:** get out of the children's deck and up into the rooms above."),
 ("**Place:** the Janitor's rooms. Tall green wallpaper, brown cupboards that lean, workshop, toy store, clocks, library. The first really furnished rooms.",
  "**Place:** the Janitor's rooms. Tall green wallpaper, brown cupboards that lean, workshop, toy store, clocks, library. The first really furnished rooms.\n\n**Goal:** escape the man who keeps the children, and shut him off for good."),
 ("**Place:** big tiled work rooms, brass and iron, cold store, pantry, twin bedroom, wash-up hall. Warm light at last, but dirty.",
  "**Place:** big tiled work rooms, brass and iron, cold store, pantry, twin bedroom, wash-up hall. Warm light at last, but dirty.\n\n**Goal:** cross the kitchen past two cooks and leave on their own hook line."),
 ("**Place:** first outside view of the Maw (rain, yellow sky, sea), then a Japanese-like inn with paper screens, lanterns, low tables and mountains of food.",
  "**Place:** first outside view of the Maw (rain, yellow sky, sea), then a Japanese-like inn with paper screens, lanterns, low tables and mountains of food.\n\n**Goal:** get past the feasting crowd and follow the Lady up."),
 ("**Place:** private rooms, violet and dark red damask, broken or covered mirrors, dolls, dummies. Very quiet.",
  "**Place:** private rooms, violet and dark red damask, broken or covered mirrors, dolls, dummies. Very quiet.\n\n**Goal:** beat the Lady and walk out of the ship."),
 ("**Place:** flooded lowest deck, green water, drowned furniture. **Enemy:** leeches, one Eye, the Granny.",
  "**Place:** flooded lowest deck, green water, drowned furniture. **Enemy:** leeches, one Eye, the Granny. **Goal:** cross the flood and reach the hatch upward."),
 ("**Place:** engine deck: furnace, coal, rails, the Janitor's workshop. **Enemy:** the Janitor.",
  "**Place:** engine deck: furnace, coal, rails, the Janitor's workshop. **Enemy:** the Janitor. **Goal:** get the lift running with the Nomes' help and ride up."),
 ("**Place:** the Lady's private house: library, galleries, piano room. **Enemy:** the Lady, the Eye, Shadow Children.",
  "**Place:** the Lady's private house: library, galleries, piano room. **Enemy:** the Lady, the Eye, Shadow Children. **Goal:** find the three statues that open the last door."),
])

# characters: add looks and role
p = os.path.join(D, "05-story-and-characters.md")
t = open(p, encoding="utf-8").read()
looks = {
 "**Six**": "Yellow raincoat, hood over the eyes, bare feet (`002-six-cut-out.jpg`); the hero",
 "**The Janitor**": "Tiny body, endless arms, skin folded over his eyes, small hat (`003-janitor-cut-out.jpg`); keeper of the children",
 "**The Twin Chefs**": "Two bell-shaped men with mask-like faces and high hats (`004-twin-chefs-cut-out.jpg`); the cooks",
 "**The Guests**": "Egg-shaped bodies in good clothes (`005-guest-cut-out.jpg`); the ones who are fed",
 "**The Lady**": "Tall and thin, long robe, white mask, hair in a bun (`006-lady-cut-out.jpg`); ruler of the ship",
 "**Nomes**": "Grey cone hat, no face (`007-nome-cut-out.jpg`); shy helpers and collectibles",
 "**The Runaway Kid**": "Messy dark hair, blue jumper, shackle on the ankle (`079-secrets-of-the-maw-key-art.jpg`); hero of the add-ons",
 "**The Granny**": "Pale, wrinkled swimmer with long hands (`082-sofa-and-granny-hand.jpg`); hunter of the Depths",
 "**Shadow Children**": "Dark children with white faces (`093-torch-against-shadow-children.jpg`); guards of the Residence",
}
lines = t.split("\n")
out, inside, done = [], False, 0
for ln in lines:
    if ln.startswith("| Name | Official words |"):
        inside = True
        out.append(ln.replace("| Name |", "| Name | Looks and role |", 1)); continue
    if inside and ln.startswith("|---"):
        out.append("|---" + ln); continue
    if inside and ln.startswith("|"):
        cells = ln.split("|")
        name = cells[1].strip()
        if name in looks:
            cells.insert(2, " " + looks[name] + " "); done += 1
            out.append("|".join(cells)); continue
        print("no looks for", name)
    elif inside:
        inside = False
    out.append(ln)
open(p + ".tmp", "w", encoding="utf-8", newline="\n").write("\n".join(out))
os.replace(p + ".tmp", p)
print("05 rows", done)

# sources: date column
q = os.path.join(D, "_work", "tmp", "mk12.py")
s = open(q, encoding="utf-8").read()
a = '''        L.append("| Address | What came from it |")
        L.append("|---|---|")
        for url, day, ans, text in items:
            L.append("| %s | %s |" % (url, text))'''
b = '''        L.append("| Address | Read on | What came from it |")
        L.append("|---|---|---|")
        for url, day, ans, text in items:
            L.append("| %s | %s | %s |" % (url, day, text))'''
assert s.count(a) == 1
s = s.replace(a, b)
a2 = '''        L.append("| Address | Answer | What it is and what is missing |")
        L.append("|---|---|---|")
        for url, day, ans, text in items:
            L.append("| %s | %s | %s |" % (url, ans, text))'''
b2 = '''        L.append("| Address | Read on | Answer | What it is and what is missing |")
        L.append("|---|---|---|---|")
        for url, day, ans, text in items:
            L.append("| %s | %s | %s | %s |" % (url, day, ans, text))'''
assert s.count(a2) == 1
s = s.replace(a2, b2)
open(q, "w", encoding="utf-8").write(s)
print("mk12 updated")
