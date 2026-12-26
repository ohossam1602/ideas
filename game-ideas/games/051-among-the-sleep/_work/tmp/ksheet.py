import sys, os, glob
from PIL import Image, ImageDraw
base = r"D:\Omar Games\games\051-among-the-sleep"
want = sys.argv[2:]
out = sys.argv[1]
cells = []
for n in want:
    p = glob.glob(os.path.join(base, "images", n + "-*.jpg"))[0]
    im = Image.open(p).convert("RGB")
    im.thumbnail((640, 420), Image.LANCZOS)
    c = Image.new("RGB", (640, 440), "white")
    c.paste(im, ((640 - im.width) // 2, 20 + (420 - im.height) // 2))
    ImageDraw.Draw(c).text((6, 4), os.path.basename(p), fill="black")
    cells.append(c)
rows = (len(cells) + 1) // 2
S = Image.new("RGB", (1288, rows * 448), "gray")
for i, c in enumerate(cells):
    S.paste(c, ((i % 2) * 648, (i // 2) * 448))
S.save(out, quality=80)
print(out, S.size)
