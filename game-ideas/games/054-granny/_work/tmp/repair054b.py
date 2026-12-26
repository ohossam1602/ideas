import io, sys
R = "D:/Omar Games/games/054-granny/"
C = "D:/Omar Games/checks/054-1.md"
E = [
 (R+"01-gameplay.md", "No source says that crouching makes you quieter or harder to see; not found.",
  "Crouching makes you smaller, lowers the view and slows you down (fan wiki, search result only). Whether it also makes you quieter or harder to see in this game was not found; a walkthrough of the third part, Granny 3, says it makes you quieter there (appgamer.com, June 2021)."),
 (R+"06-sound-and-music.md", "- Press (Android Authority, Aprasi, BlueStacks) tells you to listen for her steps.",
  "- Press (Aprasi, BlueStacks) speaks of her footsteps as something you listen for."),
 (R+"07-controls-and-interface.md", "Players have asked for one since the first weeks (Ctrl for crouching, December 2018) and still in February 2025 (keys that can be changed); it is worst for French keyboards, where W A S D lies wrongly (August 2019).",
  "One player wished for Ctrl to crouch in the first weeks (December 2018); a way to change the keys is asked for from August 2019 (French keyboards, where W A S D lies wrongly) to February 2025."),
 (R+"09-what-players-disliked.md", "Half of the bad reviewers had played less than 3.1 hours when they wrote;",
  "Half of those with text were written after less than 3.1 hours of play;"),
 (R+"12-sources.md", "Granny 3: way out over drawbridge and gate, lockpick |",
  "Granny 3: way out over drawbridge and gate, lockpick; crouching is quieter there |"),
 (R+"12-sources.md", "https://granny.fandom.com/wiki/Crouching (says nothing on noise)",
  "https://granny.fandom.com/wiki/Crouching (smaller, lower view, slower; nothing on noise)"),
 (C, "Plain steps: not found. The fan site", "Plain steps, and whether crouching is quieter here: not found (a Granny 3 guide says quieter for that game). The fan site"),
 (C, "8. Done: `09`: 90 of the bad reviews refunded, 76 of the 579 with text.",
  "8. Done: `09`: 90 of the bad reviews refunded, 76 of the 579 with text; the 3.1 h in the same sentence is now tied to the 579 too."),
 (C, "The first key-change wish found is December 2018 (P31, Ctrl for crouching), earlier than August 2019.",
  "`07`: a Ctrl wish in December 2018 (P31); changeable keys asked for from August 2019 to February 2025."),
]
out = {}
for f, a, b in E:
    s = out.get(f) or io.open(f, encoding="utf-8", newline="").read()
    if s.count(a) != 1:
        print("PROBLEM", f, s.count(a), a[:80]); sys.exit(1)
    out[f] = s.replace(a, b)
for f, s in out.items():
    io.open(f, "w", encoding="utf-8", newline="").write(s)
    print("written", f)
