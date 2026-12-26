import sys
def rep(fn, old, new):
    s = open(fn, encoding='utf-8').read()
    if s.count(old) != 1:
        sys.exit("count %d in %s: %s" % (s.count(old), fn, old[:60]))
    open(fn, 'w', encoding='utf-8', newline='\n').write(s.replace(old, new))
    print("ok", fn, old[:40])
f = '11-how-ours-could-be-better.md'
rep(f, "| Commentary by the makers as objects in the rooms | players who finished enjoy it |",
       "| Commentary by the makers as objects in the rooms | reviewers recommend it for a second run (P480, P708) |")
rep(f, "A short note before the start: slow, quiet, no weapons, play with headphones if you can (answers 09-7). The studio found that such a note changed how players played.",
       "A short note before the start: slow, quiet, no weapons, play with headphones if you can, and this is not a game to win (answers 09-7). Grip said that a player who plays to win drops the role-play to stay alive (talk reported by Game Developer, 2011).")
rep(f, "- Optional VR later; players asked for it and a fan mod exists.",
       "- Optional VR later: players asked for it (Frictional FAQ) and a fan VR mod is mentioned (P810, 2023).")
rep(f, "Grip himself said the impact often drops halfway.",
       "Grip himself said that players commonly feel the game loses much of its impact halfway through (interview).")
