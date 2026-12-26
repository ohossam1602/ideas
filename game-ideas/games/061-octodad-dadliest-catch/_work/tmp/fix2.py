BASE = "D:/Omar Games/games/061-octodad-dadliest-catch/"
R = []
def r(f, old, new): R.append((f, old, new))
r("05-story-and-characters.md", "instead of taking revenge (`106-family-in-wrecked-cafeteria.jpg`).", "instead of taking revenge.")
r("05-story-and-characters.md", "| The secret is out, and nobody leaves. One question stays open on purpose. |", "| The secret is out, and nobody leaves (`106-family-in-wrecked-cafeteria.jpg`). One question stays open on purpose. |")
r("07-controls-and-interface.md", "| Speedrun clock | top left, optional since Oct 2014 | two clocks, orange and blue (our guess: whole story and current level) | `103-speedrun-clocks.jpg` |",
  "| Speedrun clock | top left, optional | two clocks, orange and blue. Reviews speak of level times and makers' times to beat in Free Play, and a story timer came with the patch of 14 Oct 2014; which of these the picture shows was not found | `103-speedrun-clocks.jpg` |")
r("images/index.md", "The optional clock is small and stays out of the middle; two numbers give the long race and the current part.", "An optional clock is small and stays out of the middle, so it does not disturb the room.")
r("01-gameplay.md", "On **Easy** suspicion is as good as switched off: you can walk past every biologist, only the scenes that kill at once remain (trophy guide; TV Tropes).",
  "On **Easy** watchers hardly see you: two trophy guides say you can simply walk or run past everyone.")
r("02-content.md", "difficulty can be chosen; on Easy the bar does not rise except for sure defeats such as the chef |", "difficulty can be chosen; on Easy one can walk past watchers almost unseen (trophy guides) |")
r("07-controls-and-interface.md", "| Easy mode without rising bar |", "| Easy mode in which watchers hardly see you |")
r("04-art-and-look.md", "| Side effect | on low settings the long grass was not drawn and a player had to mow blind (Steam) |",
  "| A fault one player reports | in chapter 2 the grass to be cleared was not shown, and he weeded blind for a long while (translated from Chinese, 2018) |")
r("04-art-and-look.md", "and there he is in fact harder to see.", "and there he is in fact harder to see. The secret level breaks the rule on purpose: one blue and black shapes.")
r("02-content.md", "Hated: shed roof (one player needed 40 minutes, another over an hour) and crane.", "Hated: shed roof (one player spent 40 minutes on it without getting the tie, another needed more than an hour) and crane.")
r("images/index.md", "Plan view of the same level five months later (March 2012): more bends, a cross-shaped corridor and many red and blue zones.",
  "Plan view of the church level in the editor, nine months into development (March 2012): many bends, a cross-shaped corridor and many red and blue zones.")
texts = {}
for f, old, new in R:
    if f not in texts: texts[f] = open(BASE + f, encoding="utf-8", newline="").read()
    c = texts[f].count(old)
    if c == 1: texts[f] = texts[f].replace(old, new)
    else: print("FAILED", f, c, old[:80])
for f, t in texts.items(): open(BASE + f, "w", encoding="utf-8", newline="").write(t)
print("done", len(R))
