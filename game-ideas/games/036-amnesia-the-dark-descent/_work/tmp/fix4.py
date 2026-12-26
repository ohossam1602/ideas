import pathlib
def rep(f, old, new):
    p = pathlib.Path(f); s = p.read_text("utf-8")
    assert s.count(old) == 1, (f, old, s.count(old))
    p.write_text(s.replace(old, new), "utf-8", newline="\n")
F = "09-what-players-disliked.md"
rep(F, "The figures \"about n of 1,037\" are our reading tallies", "Figures of the form \"about ... of 1,037\" are our reading tallies")
rep(F, "a keyword count for \"no penalty for death\" finds 32 negative and 11 positive.", "a keyword count finds remarks that death has no cost in 32 negative and 11 positive reviews.")
rep(F, "- **Why:** a game of 2010 on many later systems; physics objects can jam; one autosave place.", "- **Why:** a game of 2010 on many later systems; physics objects can jam; no free saving to get out of it.")
rep(F, "- **Press:** some PC builds had bugs; official site warns that built-in graphics will likely not work.", "- **Makers:** the official site warns that built-in graphics chips will likely not work.")
rep(F, "- **Press:** readers' comments under a GameCritics review report that the demo made them sick.", "- **Also:** readers' comments under a GameCritics review say that the demo made them sick; reviewers did not make it a main complaint.")
rep(F, "- **Press:** a user score on Metacritic (October 2026) says the same; critics of 2010 mostly praised it.", "- **Press:** critics of 2010 mostly praised the soft deaths; Worthplaying only noted that the game moves or removes what killed you. A player rating on Metacritic (October 2026) complains of no consequences.")
rep(F, "Free saving (N149, N152), a map (N1004), a field-of-view and view-sway switch, self-defence, borderless window (N1027), Russian menus in the first years (N205), Chinese text (added March 2019).", "Free saving (N149, N152), a map (N1004), a field-of-view and view-sway switch, self-defence, borderless window (N1027), Russian menus (N205), Chinese text (added March 2019).")
rep(F, "Critics in 2010 gave 8 to 9 of 10 and praised fear and light;", "Critics in 2010 mostly gave 8 to 9 of 10 and praised fear and light;")
