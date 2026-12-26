import pathlib, sys
sys.stdout.reconfigure(encoding="utf-8")
b = pathlib.Path(r"D:/Omar Games/games/036-amnesia-the-dark-descent/images")
ix = b / "index.md"
t = ix.read_text("utf-8")
def rep(a, c):
    global t
    n = t.count(a)
    if n != 1:
        print("PROBLEM", n, a[:70]); return
    t = t.replace(a, c)
names = {"001-rainy-hall-armour-and-petals.jpg": "001-rainy-hall-armour-and-pink-trail.jpg",
         "005-gallery-paintings-petals.jpg": "005-gallery-paintings-pink-trail.jpg",
         "049-memory-with-glowing-petals.jpg": "049-memory-red-trail-to-the-refinery.jpg"}
for a, c in names.items():
    (b / a).rename(b / c)
    rep(a, c)
rep("a barred gate under three candles, pink petals on the carpet | One small light at the end pulls the player forward and the bright petals mark the way without an arrow",
    "a barred gate under three candles, drops of the pink liquid trail on the carpet | One small light at the end pulls the player forward and the bright drops mark the way without an arrow")
rep("uneven stone floor, petals on a red carpet | A room needs only one cold light source and one colour accent (the petals) to be readable while most of it stays black",
    "uneven stone floor, drops of the pink trail and small red rose petals along a red carpet | A room needs only one cold light source and one colour accent (the trail) to be readable while most of it stays black")
rep("an overturned table, a chair and a trail of pink petals |", "an overturned table, a chair and large splashes of the pink trail on boards and rug |")
rep("a small red banner and a few petals |", "a small red banner and a few tiny drops of the pink trail |")
rep("a glass table and petals on the cobbles |", "a glass table and drops of the pink trail on the cobbles |")
rep("Carved columns and glowing red petals in strong blur, subtitle of a talk between Daniel and Alexander |",
    "Memory in the Entrance Hall in strong blur: the foot of a carved column, glowing drops of the red trail on the floor and the subtitle of a talk between Daniel and Alexander |")
ix.write_text(t, "utf-8")
print(t.count("\n| 0"), len(list(b.glob("*.jpg"))), "petal" in t, t.count("petal"))
