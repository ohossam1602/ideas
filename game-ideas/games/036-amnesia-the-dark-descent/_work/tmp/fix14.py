import sys
def rep(fn, old, new):
    s = open(fn, encoding='utf-8').read()
    if s.count(old) != 1:
        sys.exit("count %d in %s: %s" % (s.count(old), fn, old[:60]))
    open(fn, 'w', encoding='utf-8', newline='\n').write(s.replace(old, new))
    print("ok", fn, old[:40])
rep('00-overview.md', "Our studio does not make some things this game has: laudanum (an opium drug) as medicine, a potion of forgetting, rituals and a magic orb, naked prisoners, torture shown as a system, a wine cellar, slaughtered pigs. They are described soberly in this manual. Clean replacements are in `11-how-ours-could-be-better.md`.",
    "Our studio does not make some things this game has: laudanum (an opium drug) as medicine, a potion of forgetting, rituals and a magic orb, naked prisoners. As a caution of our own we put the same mark on three things the studio's list does not clearly name: torture shown as a system, a wine cellar, slaughtered pigs. All are described soberly in this manual. Clean replacements are in `11-how-ours-could-be-better.md`.")
rep('11-how-ours-could-be-better.md', "| **Torture as a system to collect something** (**not for ours**) | studio rule |", "| **Torture as a system to collect something** (**not for ours**) | our caution: not on the studio's list, but it feeds the ritual |")
rep('11-how-ours-could-be-better.md', "| **Wine cellar** (**not for ours**) | studio rule |", "| **Wine cellar** (**not for ours**) | our caution: alcohol, though not shown as good |")
rep('11-how-ours-could-be-better.md', "| **Slaughtered pigs** (**not for ours**) | studio rule |", "| **Slaughtered pigs** (**not for ours**) | our caution: pork, though not shown as good |")
