import sys
sys.stdout.reconfigure(encoding="utf-8")
B = r"D:/Omar Games/games/055-neighbours-from-hell/"
def rep(name, old, new):
    p = B + name
    t = open(p, encoding="utf-8", newline="").read()
    if t.count(old) != 1:
        print("NOT", name, t.count(old), old[:70]); return
    open(p, "w", encoding="utf-8", newline="").write(t.replace(old, new)); print("ok", name)
rep("00-overview.md", "It is built on the console version of 2005, and that explains most complaints about it (see 09).",
    "It is built on the console version of 2005 (players say so; the Russian Wikipedia says its cut episodes and tutorials were already missing there), and that explains most complaints about it (see 09).")
rep("09-what-players-disliked.md", "is built on the 2005 console version (RC5, RC62, RB15), not on the 2003 PC game.",
    "is built on the 2005 console version (RC5, RC62, RB15; the Russian Wikipedia adds that its cut episodes and tutorials were missing there too), not on the 2003 PC game.")
