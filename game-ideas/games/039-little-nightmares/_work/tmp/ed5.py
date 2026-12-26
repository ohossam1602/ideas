import os, sys
sys.stdout.reconfigure(encoding="utf-8")
D = r"D:\Omar Games\games\039-little-nightmares"
E = {
 "01-gameplay.md": [(
  "- **You lose at one touch.** There is no life bar, no healing, no weapon. A monster's hand, a leech, the light of the Eye, steam, electrified bars and falls from a height all end the try at once (guide).",
  "- **You lose at one touch.** There is no life bar, no healing, no weapon. A monster's hand, a leech, the light of the Eye, steam, electrified bars and falls from a height all end the try at once (guide).\n- **What a catch looks like** (American age board ESRB): the big adults eat her whole, a Chef puts her into an oven or pot, leeches strangle her. The Eye turns her to stone. So each enemy has its own end.")],
 "02-content.md": [(
  "- **Around the game:** comics, a podcast (The Sounds of Nightmares), a novel (The Lonely Ones, 2025), a mobile game (Very Little Nightmares, 2019), two sequels and a VR game (Steam news, Wikipedia).",
  "- **Around the game:** comics, a podcast (The Sounds of Nightmares), a novel (The Lonely Ones, 2025), a mobile game (Very Little Nightmares, 2019), two sequels and a VR game (Steam news, Wikipedia), and a place in season 2 of the series Secret Level, announced for summer 2027 (Steam news, 11 December 2026).")],
 "03-progression-and-economy.md": [(
  "7. **Things around the game:** figures, comics, a novel, a podcast with over 2 million listens by September 2025 (Steam news).",
  "7. **Things around the game:** figures, comics, a novel, a podcast with over 2 million listens by September 2025 (Steam news), and in summer 2027 a place in season 2 of the series Secret Level (Steam news, 11 December 2026).")],
}
for f, pairs in E.items():
    p = os.path.join(D, f)
    t = open(p, encoding="utf-8").read()
    bad = 0
    for old, new in pairs:
        n = t.count(old)
        if n != 1:
            print(f, "COUNT", n, old[:90]); bad += 1; continue
        t = t.replace(old, new)
    open(p + ".tmp", "w", encoding="utf-8", newline="\n").write(t)
    os.replace(p + ".tmp", p)
    print(f, "problems", bad)
