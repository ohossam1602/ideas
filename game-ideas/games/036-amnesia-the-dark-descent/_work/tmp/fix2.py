import pathlib
def rep(f, old, new):
    p = pathlib.Path(f); s = p.read_text("utf-8")
    assert s.count(old) == 1, (f, old, s.count(old))
    p.write_text(s.replace(old, new), "utf-8", newline="\n")
F = "01-gameplay.md"
rep(F, "the hint \"monsters find you more easily when you are mad\" is not true", "the hint that monsters find you more easily when you are mad (our wording) is not true")
rep(F, "oil and the letter: \"you chose to forget, kill Alexander, a shadow hunts you\"", "oil and the letter, which says that he chose to forget, must kill Alexander and is hunted by a shadow")
rep(F, "| \"were ruining the atmosphere\" (previewers, 2010) |", "| previewers said they were \"ruining the atmosphere\" (2010) |")
F = "04-art-and-look.md"
rep(F, "In the reviews read, \"dated look or controls\" appears in about 87", "In the reviews read, complaints about a dated look or old controls appear in about 87")
