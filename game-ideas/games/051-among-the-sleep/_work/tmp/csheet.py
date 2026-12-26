import sys, os, glob
from PIL import Image, ImageDraw
base = r"D:\Omar Games\games\051-among-the-sleep\_work\cand"
out = sys.argv[1]
cells = []
for n in sys.argv[2:]:
    p = sorted(glob.glob(os.path.join(base, n + "*")))[0]
    im = Image.open(p).convert("RGB")
    im.thumbnail((480, 300), Image.LANCZOS)
    c = Image.new("RGB", (480, 320), "white")
    c.paste(im, ((480 - im.width) // 2, 20 + (300 - im.height) // 2))
    ImageDraw.Draw(c).text((6, 4), os.path.basename(p), fill="black")
    cells.append(c)
rows = (len(cells) + 1) // 2
S = Image.new("RGB", (968, rows * 328), "gray")
for i, c in enumerate(cells):
    S.paste(c, ((i % 2) * 488, (i // 2) * 328))
S.save(out, quality=80)
print(out, S.size)
