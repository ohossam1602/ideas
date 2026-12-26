B = "D:/Omar Games/games/014-firefighting-simulator-the-squad/"
JOBS = [
    ("02-content.md",
     "| First real forest fire; October 2022; uses the most water | Steam news; guide |",
     "| First real forest fire; October 2022; uses the most water | Steam news; guide; `040-forest-fire-victim-carry.jpg`, `074-forest-fire-two-hoses-switch.jpg` |"),
    ("02-content.md",
     "| Set piece that players name most often; November 2022 | Steam news; `041-plane-crash-by-the-lake.jpg` |",
     "| Set piece that players name most often; November 2022 | Steam news; `041-plane-crash-by-the-lake.jpg`, `097-plane-call-victim-over-rocks.jpg`, `042-plane-wreck-switch-version.jpg` |"),
    ("02-content.md",
     "`077-showroom-2017-hall.jpg` to `080-showroom-2017-t-rex-side.jpg`.",
     "`077-showroom-2017-hall.jpg` to `080-showroom-2017-t-rex-side.jpg`; on the street `069-ladder-trucks-responding.jpg`, `072-t-rex-side-view-switch.jpg`."),
]
for f, old, new in JOBS:
    p = B + f
    s = open(p, encoding="utf-8").read()
    n = s.count(old)
    print(f, n, old[:40])
    if n == 1:
        open(p, "w", encoding="utf-8", newline="\n").write(s.replace(old, new))
