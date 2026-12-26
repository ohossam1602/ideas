import sys
sys.stdout.reconfigure(encoding="utf-8")
B = r"D:/Omar Games/games/055-neighbours-from-hell/"
def rep(name, old, new, count=1):
    p = B + name
    t = open(p, encoding="utf-8", newline="").read()
    if t.count(old) != count:
        print("NOT", name, t.count(old), old[:70]); return
    open(p, "w", encoding="utf-8", newline="").write(t.replace(old, new)); print("ok", name, old[:40])

m = "_work/tmp/mk12.py"
rep(m, r'''  (r"cyberly\.org/game-cheats", "Part 2 walkthroughs and part 1 notes: items, coins, rules, the steady-hand task, season awards"),''',
r'''  (r"pc-walkthroughs/neighbors-from-hell-2", "Part 2 walkthroughs: items, coins, pranks per episode, the steady-hand task"),
  (r"cyberly\.org/game-cheats/pc/", "Part 1 cheat page: season trophy thresholds, the pets that postpone the neighbour"),
  (r"pc-walkthroughs/neighbors-from-hell\.html", "Answered with the site's home page; nothing used"),''')
rep(m, r'''  (r"nextquest\.dev|rawg\.io", "Player ratings and playtime figures"),''',
r'''  (r"nextquest\.dev|rawg\.io", "Opened for player ratings and play time; not used"),''')
rep("00-overview.md", "| Sales | \"more than 200.000 units\" of the PC version worldwide (JoWooD press text on WorthPlaying, 17 January 2005). Newer sales numbers: not found (looked at Steam, VGChartz, the publisher's pages and Wikipedia) |\n",
"| Sales | \"more than 200.000 units\" of the PC version worldwide (JoWooD press text on WorthPlaying, 17 January 2005). Newer sales numbers: not found (looked at Steam, VGChartz, the publisher's pages and Wikipedia) |\n| Early design | Announced on 28 February 2003 with 14 scenarios, tasks set by the producers of the show and a popularity gauge that would end the adventure when it fell to zero (translated from GRYOnline news). The shipped game asks for a minimum viewer rating within a time limit instead (see 01) |\n")
