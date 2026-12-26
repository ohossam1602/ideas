import pathlib
def rep(f, old, new, n=1):
    p = pathlib.Path(f); s = p.read_text("utf-8")
    assert s.count(old) == n, (f, old, s.count(old))
    p.write_text(s.replace(old, new), "utf-8", newline="\n")
F = "11-how-ours-could-be-better.md"
rep(F, "\"what am I looking for?\", \"where have I not looked?\", \"show me\".", "*what am I looking for*, *where have I not looked*, *show me*.")
rep(F, "**not for ours**) | | ", "**not for ours**) | studio rule | ", 7)
rep(F, "an old science machine that needs a part only fear and pain have been used to make; the hero learns what it cost and refuses", "an old science machine with missing parts, whose owner hides what running it costs other people; the hero finds out and refuses to pay that price")
