import sys
sys.stdout.reconfigure(encoding="utf-8")
B = r"D:/Omar Games/games/055-neighbours-from-hell/"
pairs = [
 ("01-gameplay.md", '**Worked example, "TV Afternoon" (part 1, episode 2, 5 traps, 5 minutes).**',
  '**Worked example, "TV Afternoon" (part 1, episode 2, 5 minutes; the on-screen counter shows 6 tricks, see 02).**'),
 ("02-content.md", "| Pranks | 100 (own count: 4+5+6+7+8+9, 7+6+7+6, 8+10+8+9) |",
  "| Pranks | 101 (own count: 4+6+6+7+8+9, 7+6+7+6, 8+10+8+9) |"),
 ("02-content.md", "### 2. TV Afternoon | 55 % | 5 min | 5 pranks",
  "### 2. TV Afternoon | 55 % | 5 min | 6 pranks on the screen counter"),
 ("02-content.md", "- **Pranks:** laxative in the beer; toilet blocked with paper; legs of the armchair sawn; antenna; egg.\n",
  "- **Pranks:** laxative in the beer; toilet blocked with paper; legs of the armchair sawn; antenna; egg. Both guides describe these five actions, but the counter shows 0/6 and, at full marks, 6/6 (`100-episode-title-card.jpg`, `108-full-marks-with-broken-armchair.jpg`); the sixth is probably the missing toilet paper itself (guess: a WorthPlaying reviewer writes that the neighbour is upset to find it gone).\n"),
]
for name, old, new in pairs:
    p = B + name
    t = open(p, encoding="utf-8", newline="").read()
    if t.count(old) != 1:
        print("NOT", name, t.count(old), old[:60]); continue
    open(p, "w", encoding="utf-8", newline="").write(t.replace(old, new)); print("ok", name)
