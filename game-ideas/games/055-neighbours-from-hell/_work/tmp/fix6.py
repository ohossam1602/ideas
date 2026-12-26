import sys
sys.stdout.reconfigure(encoding="utf-8")
p = r"D:/Omar Games/games/055-neighbours-from-hell/11-how-ours-could-be-better.md"
t = open(p, encoding="utf-8", newline="").read()
pairs = [
 ("| A home cut open like a doll's house, everything visible | players and spectators plan together (08-4, 08-6) |",
  "| A home cut open like a doll's house, so the whole route can be read | players plan and watch together (08-4, 08-6) |"),
 ("| No spoken language | every child and country understands (08-1) |",
  "| No spoken language | every child and country understands (see 05) |"),
 ("| Items you can lay anywhere as bridges between traps | the heart of the real puzzle (08-3) |",
  "| Loose items (soap, marbles, banana skin) laid on his way as bridges between traps | the heart of the real puzzle (08-3, see 01) |"),
 ("| Hidden items that appear only after another prank | breaks chains and hides information (RB99) | all items visible; locked ones show their key |",
  "| Items that appear only after another prank | one remaster player found this the maddening part of its part 2 (RB99) | all items visible from the start; locked ones show their key |"),
 ("Spy vs. Spy (remedies) and fan mods for this series already try this; ours must show it clearly.",
  "Spy vs. Spy (traps have remedies) and a fan remaster of this series (he clears traps he notices) already try this; ours must show it clearly."),
 ("A fan editor exists for this series (PlayGround.ru) and Contraption Maker lives from sharing.",
  "A fan editor exists for this series (PlayGround.ru), and sharing keeps Contraption Maker alive (our judgement, 10-6)."),
 ("Answers 09-3 (players ask for it, P835) and serves 08-6.",
  "Answers 09-3; one player asks that his injuries stay until the level ends (P835). Serves 08-6."),
 ("A button for the whole house, a small window of the target whenever he is out of sight, no forced cut. Answers 09-7, serves 08-15.",
  "A button for the whole house, a small window of the target whenever he is out of sight, no forced cut, and every gag can be replayed afterwards (watching costs the time for the next trap, P835). Answers 09-7, serves 08-15."),
 ("a remaster critic notes that points without a ranking have no meaning (R54).",
  "one remaster player notes that the points would mean more with a ranking among friends (R54)."),
 ("hit areas of at least 9 millimetres; a choice bubble when two objects touch (players complain of tiny, close objects, P695 and RC66)",
  "hit areas of at least 9 millimetres (our suggestion); a choice bubble when two objects touch (players complain of objects close together and of wrong hit areas, P695, RC66)"),
 ("Free demo with the first three levels; the old series had demos, and one player recalls playing them and buying the full games years later (P522).",
  "Free demo with the first three levels; the old series had demos, and one player recalls playing them as a teenager and finishing the full games 15 years later (P522)."),
 ("Each was checked against the ten games in file 10 and against the series' own versions and mods; none of them was found there. Untested.",
  "Each was checked against what we read about the ten games in file 10 and about the series' own versions and fan mods; none of them was found there. Untested."),
]
for old, new in pairs:
    if t.count(old) != 1:
        print("NOT", t.count(old), old[:80]); continue
    t = t.replace(old, new); print("ok", old[:50])
open(p, "w", encoding="utf-8", newline="").write(t)
