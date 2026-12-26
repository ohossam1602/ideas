import sys, os, glob
from PIL import Image, ImageDraw
base = r"D:\Omar Games\games\051-among-the-sleep"
out = sys.argv[1]
cells = []
for n in sys.argv[2:]:
    p = glob.glob(os.path.join(base, "images", n + "-*.jpg"))[0]
    im = Image.open(p).convert("RGB")
    im.thumbnail((440, 280), Image.LANCZOS)
    c = Image.new("RGB", (440, 296), "white")
    c.paste(im, ((440 - im.width) // 2, 16 + (280 - im.height) // 2))
    ImageDraw.Draw(c).text((4, 2), os.path.basename(p), fill="black")
    cells.append(c)
rows = (len(cells) + 2) // 3
S = Image.new("RGB", (1332, rows * 302), "gray")
for i, c in enumerate(cells):
    S.paste(c, ((i % 3) * 446, (i // 3) * 302))
S.save(out, quality=78)
print(out, S.size)
