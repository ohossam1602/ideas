import io, sys, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
BASE = r"D:\Omar Games\games\051-among-the-sleep"
M = {
 "02-content.md": [
  ("(players, 2020 and 2021; which object: not found)",
   "(two players, 2020; a third, in 2021, could not open it; which object: not found)"),
 ],
 "08-what-players-liked.md": [
  ("Half of the positive writers had played less than 3.9 hours, so they speak about one single run.",
   "Half of the positive writers had played less than 3.9 hours, so many of them speak about one single run."),
  ("Say openly on the shop page that the game is gentle; the 170 disappointed \"not scary\" buyers come from the wrong promise.",
   "Say openly on the shop page that the game is gentle: about 170 of 901 negative reviews found it not frightening, while the shop called it horror (09-2)."),
  ("5. What is remembered after ten years is not a monster but a small hand on a crying mother's head: \"No words, just a simple touch.\" (2025)",
   "5. One player, writing eleven years after release, remembers not a monster but being able to pat the mother at the very end: \"No words, just a simple touch.\" (2025)"),
 ],
 "09-what-players-disliked.md": [
  ("in the newest portion (2024 to 2026) nearly every third, so the fault grows with the age of the game.",
   "in the newest portion (2024 to 2026) nearly every third, about twice the share over all years."),
  ("blurs and tears near monsters; none of it can be switched off.",
   "blurs and tears near monsters; the sway cannot be switched off."),
  ("what one bought, being small in a house, ends after about half an hour.",
   "what one bought, being small in a house, ends early and comes back only near the end."),
  ("- **What:** 50 drawings that cannot be looked at again; missing one can mean the chapter or even the game once more.",
   "- **What:** 50 drawings that, as one player notes, cannot be called up in any menu (2017); missing one can mean the chapter or even the game once more."),
 ],
 "10-similar-games.md": [
  ("That is what players miss in Teddy (09-14, 09-20).",
   "That is what players miss in Teddy (09-14 and the smaller points of 09)."),
  ("1. **None of these fourteen puts the player into the body of a two-year-old.** Even the relatives with children use older ones or show them from outside. Whether some small game outside this list has taken that place was not checked.",
   "1. **None of these fourteen is played from start to end in the body of a two-year-old.** The games with child heroes use older children or show them from outside. Whether some small game outside this list has taken that place was not checked."),
  ("4. Being short is forgiven when the story holds: Papo & Yo lasts about four hours and has 94 %.",
   "4. Being short is forgiven when the story holds (own view): Papo & Yo lasts about four hours and has 94 %."),
 ],
}
ok = True
for name, pairs in M.items():
    p = os.path.join(BASE, name)
    t = open(p, encoding="utf-8", newline="").read()
    for old, new in pairs:
        c = t.count(old)
        if c != 1:
            print("MISS", name, c, old[:90]); ok = False; continue
        t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="").write(t)
    print(name, "done")
print("ALL OK" if ok else "SOME MISSED")
