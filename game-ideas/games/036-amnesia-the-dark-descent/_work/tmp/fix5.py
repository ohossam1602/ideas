import pathlib
def rep(f, old, new):
    p = pathlib.Path(f); s = p.read_text("utf-8")
    assert s.count(old) == 1, (f, old, s.count(old))
    p.write_text(s.replace(old, new), "utf-8", newline="\n")
rep("09-what-players-disliked.md", "- **Press:** critics of 2010 mostly praised the soft deaths; Worthplaying only noted that the game moves or removes what killed you. A player rating on Metacritic (October 2026) complains of no consequences.",
    "- **Press:** no critic read made this a complaint. A player's rating on Metacritic (October 2026) does: no consequences for death.")
