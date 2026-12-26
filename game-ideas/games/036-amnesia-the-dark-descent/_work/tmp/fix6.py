import pathlib
def rep(f, old, new):
    p = pathlib.Path(f); s = p.read_text("utf-8")
    assert s.count(old) == 1, (f, old, s.count(old))
    p.write_text(s.replace(old, new), "utf-8", newline="\n")
F = "08-what-players-liked.md"
rep(F, "\"About n of 999\" is our reading tally;", "Figures of the form \"about ... of 999\" are our reading tallies;")
rep(F, "- **Press:** the studio counted over 180 mods on the Workshop by October 2023; ModDB lists 1,092.", "- **Numbers:** the studio counted over 180 mods on the Steam Workshop by October 2023 (Steam news); ModDB listed 1,092 on 25 December 2026.")
