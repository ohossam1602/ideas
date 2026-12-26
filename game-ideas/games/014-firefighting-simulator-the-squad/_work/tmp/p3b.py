B = "D:/Omar Games/games/014-firefighting-simulator-the-squad/"
JOBS = [
    ("01-gameplay.md",
     "staying in the fire too long loses the call (publisher's answer to N206), which the patch notes call \"blacking out\". The same player",
     "staying in the fire too long makes the figure black out (a patch note speaks of \"blacking out due to a fire\") and the call is lost (publisher's answer to N206). The same player"),
    ("02-content.md",
     "| Behind The Fast Food | B | Back yard of a fast-food place with a car wreck | The hot wreck hurts | Steam news |",
     "| Behind The Fast Food | B | Back yard of a fast-food place with a car wreck | The hot wreck hurts | Steam news; perhaps `088-arrival-film-good-food-place.jpg` (guess) |"),
    ("02-content.md",
     "| Car fire within a building; November 2022 | Steam news |",
     "| Car fire within a building; November 2022 | Steam news; `095-diner-burnt-car-last-flame.jpg` |"),
    ("04-art-and-look.md",
     "`086-arrival-film-skip-button-diner.jpg`, `095-diner-burnt-car-last-flame.jpg` |",
     "`086-arrival-film-skip-button-diner.jpg`, `094-diner-room-full-of-fire.jpg`, `095-diner-burnt-car-last-flame.jpg` |"),
]
for f, old, new in JOBS:
    p = B + f
    s = open(p, encoding="utf-8").read()
    n = s.count(old)
    print(f, n, old[:40])
    if n == 1:
        open(p, "w", encoding="utf-8", newline="\n").write(s.replace(old, new))
