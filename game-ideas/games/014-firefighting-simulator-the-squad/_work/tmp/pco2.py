import runpy, sys

B = "D:/Omar Games/games/014-firefighting-simulator-the-squad/"
JOBS = [
    ("01-gameplay.md",
     'a mate calls "that chemical fire needs a CO2 extinguisher" (`043-chemical-fire-needs-co2.jpg`)',
     'a mate calls "Captain, that chemical fire needs a CO2 extinguisher" (translated from Japanese, `043-chemical-fire-needs-co2.jpg`)'),
    ("06-sound-and-music.md",
     '"Captain, that chemical fire needs a CO2 extinguisher", "The victim is safe, boss",',
     '"Captain, that chemical fire needs a CO2 extinguisher" (translated from a Japanese subtitle), "The victim is safe, boss",'),
    ("07-controls-and-interface.md",
     'during the call: "that chemical fire needs a CO2 extinguisher" (`043-chemical-fire-needs-co2.jpg`).',
     'during the call: "Captain, that chemical fire needs a CO2 extinguisher" (translated from a Japanese subtitle, `043-chemical-fire-needs-co2.jpg`).'),
]
for f, old, new in JOBS:
    p = B + f
    s = open(p, encoding="utf-8").read()
    n = s.count(old)
    print(f, n)
    if n == 1:
        open(p, "w", encoding="utf-8", newline="\n").write(s.replace(old, new))
