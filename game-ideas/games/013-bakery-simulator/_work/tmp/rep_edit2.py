import io
p = "D:/Omar Games/games/013-bakery-simulator/09-what-players-disliked.md"
s = open(p, encoding="utf-8", newline="").read()
def sub(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new)
sub("it is the reason why many give a thumbs down to a game they like.\r\n",
    "it is the reason why many give a thumbs down to a game they like.\r\n**Reason:** players feel that the money was taken and the work dropped (N124, N346).\r\n")
sub("many more feel that the puzzles are empty. P86 and P520 see that it is missing and are glad that nobody has to wait for dough in a game.\r\n",
    "many more feel that the puzzles are empty. P86 and P520 see that it is missing and are glad that nobody has to wait for dough in a game.\r\n**Reason:** the game calls itself a simulator, so people who bake measure it against the trade, where the rising of the dough is the heart of the work (P8, P119).\r\n")
open(p, "w", encoding="utf-8", newline="").write(s)
print("ok")
