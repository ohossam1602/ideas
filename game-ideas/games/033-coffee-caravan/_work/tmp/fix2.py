import io

E = []
def e(f, old, new):
    E.append((f, old, new))

e('09-what-players-disliked.md', r'''; starting over after one angry guest made for harsh days (translated) |''', r''' |''')
e('09-what-players-disliked.md', r'''LadiesGamers and Gaming.net call failure mild (Game*Spark's reporter did speak of harsh days), while players are split''',
  r'''LadiesGamers, Gaming.net and Game*Spark call the cost of failure small, while players are split''')
e('08-what-players-liked.md', r'''the press calls it mild (LadiesGamers, Gaming.net)''', r'''the press calls its cost small (LadiesGamers, Gaming.net, Game*Spark)''')
e('D:/Omar Games/checks/033-1.md', r'''7. Mostly right, but Game*Spark does call starting over after one angry guest "harsh days": added to 09's press table. Closing sentences of 08 and 09 rewritten (press calls failure mild, players split), and 00 "special" 4 with them.''',
  r'''7. Gap right (Game*Spark also calls the penalty not very heavy). Closing sentences of 08 and 09 rewritten (the press finds the cost of failure small, players are split), and 00 "special" 4 with them.''')
e('02-content.md', r'''*guide* = Steam guide on everything the shop sells (updated 2024-12-27, after the last content update)''',
  r'''*guide* = Steam guide on what the shop sells (updated 2024-12-27, after the Ice Cream World update; it lacks the Customer Bell)''')
e('02-content.md', r'''| Devices | 54 (53 in the shop guide and the Customer Bell), plus 12 sets of dishes''',
  r'''| Devices | 54 (52 in the shop guide, plus the popsicle freezer seen in `054` and the Customer Bell), plus 12 sets of dishes''')
e('12-sources.md', r'''every device, ingredient and decoration with price, time and output''',
  r'''devices, ingredients and decorations with price, time and output (the popsicle freezer and the Customer Bell are not in it)''')
e('07-controls-and-interface.md', r'''below: "To unlock the next worlds''', r'''under the heading: "To unlock the next worlds''')
e('01-gameplay.md', r'''ringing too often, mainly late in a challenge, makes the line so long''', r'''ringing too often, "especially in day 8" of a challenge, makes the line so long''')

files = {}
bad = []
for f, old, new in E:
    if f not in files:
        files[f] = io.open(f, encoding='utf-8', newline='').read()
    n = files[f].count(old)
    if n != 1:
        bad.append((f, n, old[:90]))
        continue
    files[f] = files[f].replace(old, new)
for f, t in files.items():
    io.open(f, 'w', encoding='utf-8', newline='').write(t)
print(len(E), 'edits,', len(bad), 'not applied')
for b in bad:
    print('  MISS', b)
