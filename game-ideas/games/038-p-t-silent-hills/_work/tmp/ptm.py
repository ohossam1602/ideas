import re, sys, glob, os
base = "D:/Omar Games/games"
pat = re.compile(r"(?<![A-Za-z])(P\.?T\.?|p\.t\.?|P\.t\.?|[Pp]layable [Tt]easer|[Ss]ilent [Hh]ills)(?![A-Za-z])")
def reviews(folder, kind):
    out = []
    for f in sorted(glob.glob(f"{base}/{folder}/_work/reviews/{kind}-*.txt")):
        t = open(f, encoding="utf-8").read()
        parts = re.split(r"(?m)^(?=\[[PN]\d+ \|)", t)
        out += [p for p in parts if re.match(r"\[[PN]\d+ \|", p)]
    return out
for folder in sys.argv[1:]:
    for kind in ("positive", "negative"):
        rv = reviews(folder, kind)
        hit = [r for r in rv if pat.search(r)]
        print(folder, kind, "reviews", len(rv), "name P.T.", len(hit))
