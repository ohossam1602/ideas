B = "D:/Omar Games/games/014-firefighting-simulator-the-squad/"
JOBS = [
    ("01-gameplay.md",
     "Sources: P314 (a player who measured it in October 2022); result screens; map card. The values are not the same everywhere: the second screen, in Portuguese, gives 350 XP for a medium drive (4:29) and 200 XP for a slow mission (22:53). Because the speed bonuses do not grow with the size of a call (P314), bins are the best way to gain points, a mistake many saw (P84, P314, N81).",
     "Sources: P314 (a player who measured it in October 2022); result screens; map card. P314 found the same drive and mission bonuses in every call, long or short. One screen, in Portuguese, pays other amounts: 350 XP for a medium drive (4:29) and 200 XP for a slow mission (22:53); whether that depends on the call or on the game version is not known. Where P314's values hold, the bonuses do not grow with the size of a call, so bins are the best way to gain points, a mistake many saw (P84, P314, N81)."),
    ("03-progression-and-economy.md",
     "**What the numbers mean.** Our calculation:",
     "**What the numbers mean.** Our calculation, with P314's bonus values:"),
    ("03-progression-and-economy.md",
     "A three-storey house must be done to unlock a burning newspaper stand (N331);",
     "A burning newspaper stand comes only after a three-storey house (N331);"),
    ("02-content.md",
     "| Unlocked only after a three-storey house | N331, N266 |",
     "| Comes only after a three-storey house (N331) | N331, N266 |"),
    ("02-content.md",
     "| 1,000 XP, best quick call | P314 |",
     "| 1,000 XP, best quick call; perhaps the same call as \"Burning News\" (guess) | P314 |"),
    ("02-content.md",
     "We can prove 33 by name. **About 15 names are missing**:",
     "We can show 31 English names, and three seen only in other languages (German and Chinese, Japanese, Portuguese), which may be translations of calls already in the list. **About 15 names are missing** (14 to 17, depending on those three):"),
    ("02-content.md",
     "| Lakeview Park | Green suburb at a lake; \"Bricks Don't Burn\" lies here |",
     "| Lakeview Park | Green suburb at a lake; \"Bricks Don't Burn\" (translated) lies here |"),
    ("06-sound-and-music.md",
     "The fire, the horn and the doors sound excellent,",
     "The fire, the horn and the sucking noise before a backdraft sound excellent,"),
    ("07-controls-and-interface.md",
     "A **truck sign** marks calls with a long drive, a **fire sign** those about the fire (FAQ).",
     "Calls with a **truck sign** \"have a bigger driving part\" and put the licensed trucks forward; the others carry a **fire sign** (FAQ)."),
]
for f, old, new in JOBS:
    p = B + f
    s = open(p, encoding="utf-8").read()
    n = s.count(old)
    print(f, n, old[:40])
    if n == 1:
        open(p, "w", encoding="utf-8", newline="\n").write(s.replace(old, new))
