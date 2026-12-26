B = "D:/Omar Games/games/014-firefighting-simulator-the-squad/"
JOBS = [
    ('The corner marks say "park here" without a word',
     'The corner marks show where to park without a word'),
    ('goal list "Quench bathroom, living room, roof",',
     'goal list "Quench all fires" with bathroom, living room and roof,'),
    ('small red band "fast mission time is over" (Japanese)',
     'small red band "fast mission time is over" (translated from Japanese)'),
    ('Results screen in German for the mission "Bricks don\'t burn":',
     'Results screen in German for the mission "Ziegel brennen nicht" (translated: bricks don\'t burn):'),
    ('one firefighter carries a man out while a second kneels and covers him with water',
     'one firefighter carries a man out while a second kneels and sprays the burning racks to cover him'),
    ('player carries a man in a pink shirt to the engine',
     'player carries a man in a light shirt to the engine'),
    ('The whole fighting rule in one picture: aim at the sign, wait until it shrinks. Players called this "spraying icons"',
     'The whole fighting rule in one picture: aim at the sign, wait until it shrinks. One player calls it "watering icons" (translated from French, N6)'),
]
p = B + "images/index.md"
s = open(p, encoding="utf-8").read()
for old, new in JOBS:
    n = s.count(old)
    print(n, old[:50])
    if n == 1:
        s = s.replace(old, new)
open(p, "w", encoding="utf-8", newline="\n").write(s)
