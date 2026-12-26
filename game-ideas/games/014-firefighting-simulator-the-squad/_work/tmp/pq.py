B = "D:/Omar Games/games/014-firefighting-simulator-the-squad/"
JOBS = [
    ("01-gameplay.md",
     'Goals name the room; a label tells the state: "Victim is unconscious, but seems okay" |',
     'Goals name the room and the state, such as "incapacitated victim in bedroom" (`017-arrival-squad-and-hydrant-line.jpg`) or "unconcious victim in bathroom" (`027-rescue-past-ladder-victim-is-safe.jpg`, the game\'s own spelling) |'),
    ("01-gameplay.md",
     '**Two kinds of pins** (FAQ): a truck sign means "long drive, small fire", a fire sign means the fire itself is the task.',
     '**Two kinds of pins** (FAQ): calls with a truck sign "have a bigger driving part" and put the licensed trucks forward; the others carry a fire sign.'),
    ("01-gameplay.md",
     'were "fast" in "Bricks Don\'t Burn" (`067-results-screen-bonus-and-statistics.jpg`)',
     'were "fast" in the call that the German screen names "Ziegel brennen nicht" (translated: bricks don\'t burn; `067-results-screen-bonus-and-statistics.jpg`)'),
    ("02-content.md",
     "| Bricks Don't Burn | H (guess) |",
     "| Bricks Don't Burn (translated; seen in German and Chinese) | H (guess) |"),
    ("02-content.md",
     "| Hot Headline(s) | B |",
     "| Hot Headline(s) (translated from Japanese) | B |"),
    ("03-progression-and-economy.md",
     '"Hot Headline(s)" (1,000 XP in 3 minutes, P314), "Bricks Don\'t Burn" (P303).',
     'a "Hot Headline" call (translated; 1,000 XP in 3 minutes, P314), "Bricks Don\'t Burn" (translated, P303).'),
    ("05-story-and-characters.md",
     'it is in the names: "Bricks Don\'t Burn", "Hell\'s Shelves",',
     'it is in the names: "Batter Down The Hatches", "Hell\'s Shelves",'),
]
for f, old, new in JOBS:
    p = B + f
    s = open(p, encoding="utf-8").read()
    n = s.count(old)
    print(f, n)
    if n == 1:
        open(p, "w", encoding="utf-8", newline="\n").write(s.replace(old, new))
