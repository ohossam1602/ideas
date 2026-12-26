import os, sys
sys.stdout.reconfigure(encoding="utf-8")
p = r"D:\Omar Games\games\039-little-nightmares\09-what-players-disliked.md"
t = open(p, encoding="utf-8").read()
E = []
E.append(("| Heat | Graphics card at 80 to 95% even on low | N953, N766 |",
          "| Heat | Graphics card at 80 to 95% even on low | N953, N766 |\n| Phones | Version 1.0.14 of 17 December (year not shown) fixes a crash on iOS, a checkpoint fault and the Russian settings menus; a small shader fault stays | App Store version notes |"))
E.append(("| Destructoid 2017 | 8.5 | Later monsters weaker, last boss a \"one-trick pony\" |",
          "| Destructoid 2017 | 8.5 | Later monsters weaker, last boss a \"one-trick pony\" |\n| Polygon 2017 | 8.5 | Keyboard play \"brief, frustrating, and full of clumsy deaths\"; checkpoints set \"too far\" back; ten seconds of loading per death |"))
E.append(("The dislikes are not about taste. Nobody asks for a brighter, louder or safer world.",
          "The dislikes are hardly about taste. Few ask for a louder or safer world, and darkness is a complaint mainly where it hides the way."))
bad = 0
for old, new in E:
    n = t.count(old)
    if n != 1:
        print("COUNT", n, old[:80]); bad += 1; continue
    t = t.replace(old, new)
open(p + ".tmp", "w", encoding="utf-8", newline="\n").write(t)
os.replace(p + ".tmp", p)
print("problems", bad)
