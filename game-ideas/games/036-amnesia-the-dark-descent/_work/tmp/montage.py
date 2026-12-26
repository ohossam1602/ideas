import sys, pathlib
from PIL import Image, ImageDraw
base = pathlib.Path(r"D:/Omar Games/games/036-amnesia-the-dark-descent")
files = {f.name[:3]: f for f in (base / "images").glob("*.jpg")}
def make(nums, out, cols=3, w=520, h=330):
    rows = (len(nums) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w, rows * h), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    for i, n in enumerate(nums):
        im = Image.open(files[n]).convert("RGB")
        im.thumbnail((w - 6, h - 6))
        x, y = (i % cols) * w, (i // cols) * h
        sheet.paste(im, (x + 3, y + 3))
        d.rectangle([x + 3, y + 3, x + 45, y + 21], fill=(255, 255, 0))
        d.text((x + 8, y + 7), n, fill=(0, 0, 0))
    sheet.save(base / "_work" / "tmp" / out, quality=80)
    print(out, sheet.size)
groups = sys.argv[1:]
for g in groups:
    name, nums = g.split(":")
    make(nums.split(","), name + ".jpg")
