import re, pathlib, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
p = next(pathlib.Path(r"D:/Omar Games/games/036-amnesia-the-dark-descent/_work/pages").glob("cyberly*.txt"))
L = p.read_text("utf-8", "replace").splitlines()[86:1376]
NUM = {"a":1,"an":1,"another":1,"one":1,"two":2,"three":3,"four":4,"five":5,"six":6,"seven":7,"eight":8,"nine":9,"ten":10,"couple":2,"both":2}
heads = []
for i, s in enumerate(L):
    if re.match(r"^[A-Z][A-Z' \-/]{3,}( \[am\d+\])?$", s.strip()) and not re.search(r"TINDERBOX|JAR|OIL|ACID|DRILL|HAMMER|LAUDANUM|CHIPPER|TONIC|HEAD\.|ENDING|PIECE", s):
        heads.append((i, s.strip()))
heads.append((len(L), "END"))
show = len(sys.argv) > 1
tot = {}
for (a, h), (b, _) in zip(heads, heads[1:]):
    t = re.sub(r"\s+", " ", " ".join(L[a + 1:b]))
    row = {}
    for key, rx in (("T", r"TINDER ?BOX(ES)?"), ("O", r"JARS? OF OIL|OIL JARS?"), ("B", r"(?i:barrel of oil|oil barrel|barrels? (?:filled )?with oil)|BARRELS? OF OIL|OIL BARREL"), ("L", r"LAUDANUM")):
        n = 0
        for m in re.finditer(rx, t):
            pre = t[max(0, m.start() - 45):m.start()]
            w = [x.lower().strip(".,;") for x in pre.split()][-4:]
            k = next((NUM[x] for x in reversed(w) if x in NUM), None)
            v = k if k else (1 if not m.group(0).endswith("ES") else 2)
            n += v
            if show:
                print(f"   {key}{v} ..{pre}[{m.group(0)}]{t[m.end():m.end()+25]}")
        row[key] = n
        tot[key] = tot.get(key, 0) + n
    print(f"{h}: T{row['T']} O{row['O']} B{row['B']} L{row['L']}")
print(tot)
