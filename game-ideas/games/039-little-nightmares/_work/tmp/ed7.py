import os, sys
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

rep("01-gameplay.md", [
 ("There is no life bar, no healing, no weapon.", "There is no life bar, no healing and no weapon (the one exception is the hand mirror of the last fight)."),
 ("leeches strangle her. The Eye turns her to stone. So each enemy has its own end.", "leeches strangle her. The Eye turns her to stone (Wikipedia, Gamepressure)."),
])
rep("02-content.md", [(
 "**What collecting gives:** 13 Nomes, 10 statues, lamps and 15 bottles open concept pictures in the main menu (GamesRadar, Destructoid, players) and achievements; in the Enhanced Edition statues and Nomes also unlock the masks (section 11).",
 "**What collecting gives:** concept pictures in the main menu, and achievements. Which finds open pictures is only partly told: Destructoid says one of the two kinds of collectible does (not which one), GamesRadar speaks of collectibles in general, Gameranx says each bottle of The Residence opens one. In the Enhanced Edition statues and Nomes also unlock the masks (section 11).")])
rep("03-progression-and-economy.md", [(
 "How many there are: not found; one player had only 4 after 13.5 hours (P212)",
 "How many there are: not found (looked in all guides and the collected reviews); one player had only 4 after 13.5 hours (P212)")])
rep("05-story-and-characters.md", [
 ("| To stop the intruder |", "| To stop the intruder (my reading) |"),
 ("Names are never spoken or shown in the game. \"Six\" and \"the Maw\" reach the player from the shop text; \"Nome\" and the titles of the others from the publisher's character page and from guides; her age, nine, from Wikipedia and the press.",
  "No name is spoken or shown during play. \"Six\" and \"the Maw\" reach the player from the shop text, \"Nome\" and the titles of the others from the publisher's character page and from guides, and some achievement titles use them (\"Six's Song\", \"Ashes in the Maw\"). Her age, nine, comes from Wikipedia and the press."),
])
rep("07-controls-and-interface.md", [
 ("(read off pictures in PowerPyx's walkthroughs for the Enhanced Edition, which added tutorials)",
  "(read off PlayStation pictures in PowerPyx's walkthroughs for the Enhanced Edition, which added tutorials; on screen X is the cross button and R the right stick, both drawn as symbols)"),
 ("title, pause and chapter screens as pictures: not found)",
  "title, pause and chapter screens as pictures: not found; looked in store pictures, press reviews and guides, and two menu-picture sites refused or lack the game)"),
])
for f in ("images/index.md", "_work/keep.txt"):
    rep(f, [("The vase is the only white object in the room, so the eye goes to the thing that must be broken. After the crash the humming is gone.",
             "The pale vase in the lit middle of a dark room draws the eye to the thing that must be broken. After the crash the humming is gone.")])
