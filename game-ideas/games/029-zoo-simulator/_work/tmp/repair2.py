import sys
sys.stdout.reconfigure(encoding='utf-8')
base = 'D:/Omar Games/games/029-zoo-simulator/'
E = []
def r(f, old, new):
    E.append((f, old, new))

f = '01-gameplay.md'
r(f, "of these clouds only those for hunger are pictured.",
"pictured over a head are hunger (`062-thought-cloud-hunger.jpg`, `063-thought-cloud-food-is-missing.jpg`) and sleep, as a small \"z\" over a bear (`056-bear-pen-with-income-message.jpg`).")
r(f, "The order lines are read from pictures, except for the first animal (minutes 11 to 14), where only the result is pictured. The minutes are a guess, and so is whether washing and decorating come before or after that animal.",
"The order lines are read from pictures; the wording of the order for the first animal was not found. The minutes are a guess, and so is the place of the washing after that animal (read from pictures of before release; the demo was meant to have the washing first).")
r(f, """| 8 | Buy the washer, clean the big rock. | percent, key for dirt |
| 11 | Back to the computer: choose a rhino, choose Sunny Savannah on the map. | adoption |
| 13 | A cage stands in the grass. Open it. Give it a name. | the bond |
| 14 | Turn the tap, pour pellets. The rhino comes and eats. | care |""",
"""| 8 | Back to the computer: choose a rhino, choose Sunny Savannah on the map. | adoption |
| 10 | A cage stands in the grass. Open it. Give it a name. | the bond |
| 11 | Turn the tap, pour pellets. The rhino comes and eats. | care |
| 13 | Buy the washer, clean the big rock. | percent, key for dirt |""")

f = '02-content.md'
r(f, """| 3 | clean, place decorations, check the rating |
| 4 | first animal: a White Rhino for Sunny Savannah, released and named (the wording of this order was not found) |""",
"""| 3 | first animal: a White Rhino for Sunny Savannah, released and named (the wording of this order was not found) |
| 4 | clean, place decorations, check the rating |""")
start = "Read from players' and store pictures. Steps 1 and 2 certainly come first. The first animal comes before step 5:"
end = "The order of the other steps is our reading of the pictures (guess), least sure for 10 to 12."
s = open(base + f, encoding='utf-8', newline='').read()
i = s.index(start); j = s.index(end) + len(end)
assert s.count(start) == 1 and s.count(end) == 1
r(f, s[i:j],
"Read from players' and store pictures. Steps 1 and 2 certainly come first, and the first animal comes before step 5: two rhinos already eat in Sunny Savannah while that step is open (`038-rhinos-eating-while-you-pour.jpg`), and more Steam players have a first animal (86.6%) than have repaired Forest Burrow (75.1%). The place of steps 3 and 4 is our reading of pictures from before release (guess): the first rhino is chosen for a pen still marked \"Cleaning needed\" (`066-map-to-choose-an-enclosure.jpg`), the rating page shows one animal while the encyclopedia is still locked (`070-zoo-status-page.jpg`), and the washing ends in the order to check the rating (`032-dirt-shown-in-blue.jpg`). Against it, the makers' diary of 14 August 2023 said that the demo would ask for cleaning before the animal goes in. The order of the later steps is also our reading (guess), least sure for 10 to 12. One player also reports an order after the lesson to clean up three enclosures of one's own choice (not seen in a picture).")
r(f, "Sunny Savannah teaches welding, washing, decorating, the first animal (a rhino, released and named), the food machine and the rating.",
"Sunny Savannah teaches welding, the first animal (a rhino, released and named), washing, decorating, the rating and the food machine.")
r(f, "| first animal of many players in Forest Burrow; fed with vegetables and fruit there |",
"| adopted in Forest Burrow in one player's picture, fed with vegetables and fruit there |")
r(f, "one player that they save some time.", "one player that upgrading shovel and hammer saves some time.")

f = '09-what-players-disliked.md'
r(f, "\"There were small quirks with the translation/typo's but besides that it was a fine product!\"",
"\"There were small quirks with the translation/typo's but besides that it was a fine product!\" (got it free)")

f = '10-similar-games.md'
r(f, "the shovel's upgrades open early (at two and four open pens)",
"the shovel's upgrades open early (at two open pens, and at four with half a star)")

f = '12-sources.md'
r(f, "| Web search | the shared number of searches was used up at 01:40 | two last searches for guides |",
"| Web search | the shared number of searches was used up at 01:40; in the repair two more searches (building materials, tool upgrades) found nothing | guides, if there are any |")

files = {}
for fn, old, new in E:
    if fn not in files:
        with open(base + fn, encoding='utf-8', newline='') as h:
            files[fn] = h.read()
out = dict(files); bad = []
for fn, old, new in E:
    s = out[fn]
    if '\r\n' in s:
        if '\r\n' not in old: old = old.replace('\n', '\r\n')
        if '\r\n' not in new: new = new.replace('\n', '\r\n')
    c = s.count(old)
    if c != 1:
        bad.append((fn, c, old[:90])); continue
    out[fn] = s.replace(old, new)
if bad:
    print('NOT FOUND EXACTLY ONCE:')
    for b in bad: print(' ', b)
    sys.exit(1)
for fn, s in out.items():
    with open(base + fn, 'w', encoding='utf-8', newline='') as h:
        h.write(s)
print('applied', len(E), 'replacements in', len(out), 'files')
