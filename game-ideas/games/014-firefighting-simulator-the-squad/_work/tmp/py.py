B = "D:/Omar Games/games/014-firefighting-simulator-the-squad/"
JOBS = [
    ("00-overview.md",
     'PC Games calls it a "small, German indie team" (seen only in a search summary)',
     'According to a search summary (the page itself was not opened), PC Games describes it as a small German independent team'),
    ("12-sources.md",
     'German early report; "small German indie team" is known only from a search summary',
     'German early report; that the team is small and independent is known only from a search summary'),
]
for f, old, new in JOBS:
    p = B + f
    s = open(p, encoding="utf-8").read()
    n = s.count(old)
    print(f, n, old[:40])
    if n == 1:
        open(p, "w", encoding="utf-8", newline="\n").write(s.replace(old, new))
