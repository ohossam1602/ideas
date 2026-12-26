"""Make small contact sheets of kept pictures for a check: mk.py NAME num num ..."""
import sys, glob
from PIL import Image, ImageDraw

B = "D:/Omar Games/games/014-firefighting-simulator-the-squad/"
name, nums = sys.argv[1], sys.argv[2:]
W, H = 640, 360
sheet = Image.new("RGB", (W * 2, H * ((len(nums) + 1) // 2)), (40, 40, 40))
d = ImageDraw.Draw(sheet)
for i, n in enumerate(nums):
    p = glob.glob(B + "images/" + n + "-*.jpg")[0]
    im = Image.open(p).convert("RGB")
    im.thumbnail((W - 4, H - 4))
    x, y = (i % 2) * W, (i // 2) * H
    sheet.paste(im, (x + 2, y + 2))
    d.rectangle([x + 2, y + 2, x + 52, y + 22], fill=(255, 255, 255))
    d.text((x + 8, y + 6), n, fill=(0, 0, 0))
sheet.save(B + "_work/tmp/" + name + ".jpg", quality=85)
rows = [l for l in open(B + "images/index.md", encoding="utf-8").read().split("\n")]
for n in nums:
    for l in rows:
        if l.startswith("| " + n + "-"):
            c = l.split("|")
            print(n, "|", c[3].strip(), "|", c[4].strip())
