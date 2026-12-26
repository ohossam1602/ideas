import os, sys
from PIL import Image, ImageDraw
base = r"D:\Omar Games\games\031-house-builder\_work"
view = os.path.join(base, "view")
files = [os.path.join(view, f) for n in sys.argv[1:] for f in sorted(os.listdir(view)) if f.startswith(n + "-")]
cw, ch = 640, 376
sheet = Image.new("RGB", (2 * cw, ((len(files) + 1) // 2) * ch), (20, 20, 20))
d = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    im = Image.open(f).convert("RGB")
    im.thumbnail((cw - 4, ch - 16))
    x, y = (i % 2) * cw + 2, (i // 2) * ch
    sheet.paste(im, (x, y + 14))
    d.text((x, y), os.path.basename(f)[:50], fill=(255, 255, 0))
out = os.path.join(base, "tmp", "r2_sheet.jpg")
sheet.save(out, quality=80)
print(out)
