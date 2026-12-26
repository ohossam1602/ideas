B = "D:/Omar Games/games/014-firefighting-simulator-the-squad/"
JOBS = [
    ("images/index.md",
     'Training ground on Switch: "Open door. Look at the door and press the direction button to tell your AI to open the door", scorched metal wall, red hose box',
     'Training ground on Switch: goal "Open door" and the hint "Look at the Door and Press" (direction pad) "to tell your AI to open the Door", scorched metal wall, red hose box'),
    ("images/index.md",
     "dark green kitchen, fire in the doorway, two jets, grey flame signs",
     "dark green kitchen, fire in the doorway, several jets, grey flame signs"),
    ("images/index.md",
     'A ball of fire bursts around a running person in a dark room, small red band "fast mission time is over" (Japanese) | The flash is over in a second but needs warning signs before (smoke under the door, a rising noise). Danger that can be read feels fair',
     'Dark room: a wall of fire around another firefighter who walks through it, a man in a white shirt at the left, small red band "fast mission time is over" (Japanese) | A strong picture, but the computer mates cannot burn (01, section 7): a fire that one can walk through loses its threat'),
]
for f, old, new in JOBS:
    p = B + f
    s = open(p, encoding="utf-8").read()
    n = s.count(old)
    print(f, n, old[:40])
    if n == 1:
        open(p, "w", encoding="utf-8", newline="\n").write(s.replace(old, new))
