import re, glob
for f in sorted(glob.glob(r"D:/Omar Games/games/047-somerville/*.md")):
    t = open(f, encoding="utf-8").read()
    for q in re.findall(r'"([^"\n]{20,})"', t):
        n = len(re.findall(r"[.!?](?=\s+[A-Z]|$)", q))
        if n >= 3 or len(q) > 300:
            print(f[-40:], n, len(q), q[:200])
