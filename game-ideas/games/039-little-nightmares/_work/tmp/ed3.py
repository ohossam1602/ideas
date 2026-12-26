import os, sys
sys.stdout.reconfigure(encoding="utf-8")
p = r"D:\Omar Games\games\039-little-nightmares\04-art-and-look.md"
t = open(p, encoding="utf-8").read()
E = []
E.append(("Slight film grain and shifted colours at the borders give the feeling of old film (players, PCGamingWiki). Blood is only a stain or a pool; the hanged man and the bundles are more shocking than any wound (`012-hanged-man-room.jpg`).",
          "Slight film grain and shifted colours at the borders give the feeling of old film (players, PCGamingWiki). Blood is only a stain or a pool; the hanged man and the bundles are more shocking than any wound (`012-hanged-man-room.jpg`).\n\n"
          "**Weather** exists only outside the ship: rain in the air and water running down the plates of the hull (`057-long-ladder-on-the-hull.jpg`), a pale yellow sky over a glittering sea where the Guests come aboard (`058-anchor-chain-and-gangway.jpg`), yellow fog over a restless sea in the last picture (`078-maw-from-outside.jpg`). Inside there is none: water drips and steam blows. The game has no change of day and night (my reading)."))
E.append(("- It sways a little all the time. That gives the ship life,", "- It sways a little all the time (Polygon: every room rocks faintly, like seasickness). That gives the ship life,"))
E.append(("The makers said Tim Burton was not a model (GamingBolt).", "The makers said Tim Burton was not a model (GamingBolt). Polygon is reminded of Jim Henson's workshop with a sprinkling of Hieronymus Bosch."))
E.append(("Most changes are subtle; the style of 2017 carries it.", "Most changes are subtle; the style of 2017 carries it. On consoles one chooses a Quality or a Performance mode (PlayStation Store). For comparison, in 2017 the game ran at 1080p and 30 frames on PlayStation 4 and at 1620p and mostly 60 on PS4 Pro (Gameranx)."))
E.append(("**Old or weak:**\n- All Guests share few bodies and heads;", "**Old or weak:**\n- On a lit screen the kitchen shows that the game is not all grey: red, yellow and green (Polygon); the flaws show in the same places.\n- All Guests share few bodies and heads;"))
bad = 0
for old, new in E:
    n = t.count(old)
    if n != 1:
        print("COUNT", n, old[:80]); bad += 1; continue
    t = t.replace(old, new)
# drop the last, weak addition again
t = t.replace("- On a lit screen the kitchen shows that the game is not all grey: red, yellow and green (Polygon); the flaws show in the same places.\n", "")
t = t.replace("A new place is felt by colour before the player understands it.", "A new place is felt by colour before the player understands it. The kitchen in particular is well lit, with splashes of red, yellow and green (Polygon).")
open(p + ".tmp", "w", encoding="utf-8", newline="\n").write(t)
os.replace(p + ".tmp", p)
print("problems", bad, t.count("splashes of red, yellow and green"), t.count("**Weather**"))
