import sys
sys.stdout.reconfigure(encoding="utf-8")
p = r"D:/Omar Games/games/055-neighbours-from-hell/11-how-ours-could-be-better.md"
t = open(p, encoding="utf-8", newline="").read()
for old, new in [
 ("(players complain of tiny, close objects, 09-7 and P695)", "(players complain of tiny, close objects, P695 and RC66)"),
 ("the old series had demos and it paid off (P522).", "the old series had demos, and one player recalls playing them and buying the full games years later (P522)."),
 ("Season 1 of the old phone version was marked down for a long advert right after the first tiny level.", "Reviewers of the old phone Season 1 complained of a long advert right after the first tiny level."),
]:
    assert t.count(old) == 1, old
    t = t.replace(old, new)
open(p, "w", encoding="utf-8", newline="").write(t)
print("done")
