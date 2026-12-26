B = "D:/Omar Games/games/014-firefighting-simulator-the-squad/"
JOBS = [
    ("images/index.md",
     'Subway call after 45 minutes: street covered with red and yellow hoses, "Incapacitated victim in bedroom"',
     'A house call 45 minutes in, seen from a subway entrance: the whole street covered with red and yellow hoses, "Incapacitated victim in bedroom"'),
    ("02-content.md",
     "Only underground place; hoses through a street entrance; September 2022; random | Steam news; `066-hose-spaghetti-subway-entrance.jpg` |",
     "Only underground place; hoses through a street entrance; September 2022; random | Steam news |"),
    ("images/index.md",
     "View from above on a repaired calm yard with shed, two firefighters, hedges and the main road",
     "View from above on a calm yard with a shed, firefighters and hoses, hedges and the main road, no flame left in sight"),
]
for f, old, new in JOBS:
    p = B + f
    s = open(p, encoding="utf-8").read()
    n = s.count(old)
    print(f, n, old[:40])
    if n == 1:
        open(p, "w", encoding="utf-8", newline="\n").write(s.replace(old, new))
