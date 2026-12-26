import pathlib
def rep(f, old, new, n=1):
    p = pathlib.Path(f); s = p.read_text("utf-8")
    assert s.count(old) == n, (f, old[:40], s.count(old))
    p.write_text(s.replace(old, new), "utf-8", newline="\n")
F = "09-what-players-disliked.md"
rep(F, "- **Press:** MeriStation (6/10) called the pace slow; Engadget said", "- **Press:** MeriStation (6/10) found it suits only fans who accept its slow pace (Wikipedia summary); Engadget said")
rep(F, "XGN and Level7 disliked the ending.", "XGN and Level7 said the ending could be better (Metacritic blurbs).")
