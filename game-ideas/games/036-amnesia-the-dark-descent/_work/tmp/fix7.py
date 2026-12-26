import pathlib
def rep(f, old, new):
    p = pathlib.Path(f); s = p.read_text("utf-8")
    assert s.count(old) == 1, (f, old, s.count(old))
    p.write_text(s.replace(old, new), "utf-8", newline="\n")
F = "10-similar-games.md"
rep(F, "- **Does worse:** players called it a walking simulator more often (Grip's own comparison, 2017).",
       "- **Does worse:** people called it a walking simulator, a remark its designer did not recall about Amnesia (Grip, 2017).")
rep(F, "- **Does better:** broken lamps can be repaired; strong sound and light; no chapters of repetition.",
       "- **Does better:** broken lamps can be repaired with new bulbs; sound and light praised.")
rep(F, "- **Does worse:** only five items plus two in the hands, clumsy handling, missing instructions, manual saving and bugs.",
       "- **Does worse:** only five items plus two in the hands, clumsy handling, missing instructions, manual saving, the same places again, bugs.")
rep(F, "- **Does worse:** many telegraphed jump scares and dull small puzzles (Game Informer, among others).",
       "- **Does worse:** telegraphed jump scares (Game Informer) and small puzzles that critics found no fun.")
