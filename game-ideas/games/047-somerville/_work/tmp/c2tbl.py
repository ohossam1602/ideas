import re, glob
from PIL import Image
import sys
R = int(sys.argv[1])
B = r"D:/Omar Games/games/047-somerville"
t = open(B + "/04-art-and-look.md", encoding="utf-8").read()
for name, num, cols in re.findall(r"^\| ([^|]+?) \((\d{3})\) \| (`#[^|]+) \|", t, re.M):
    f = glob.glob(f"{B}/images/{num}-*")[0]
    im = Image.open(f).convert("RGB")
    im.thumbnail((640, 640))
    px = list(im.getdata())
    out = []
    for h in re.findall(r"#([0-9A-Fa-f]{6})", cols):
        c = tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
        n = sum(1 for p in px if sum((a-b)**2 for a, b in zip(p, c)) <= R*R)
        out.append(f"#{h} {100*n/len(px):.0f}%")
    print(num, name, "|", ", ".join(out))
