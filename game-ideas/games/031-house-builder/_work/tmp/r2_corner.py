import os, sys
from PIL import Image, ImageDraw
base = r"D:\Omar Games\games\031-house-builder\_work"
names = sys.argv[1:]
view = os.path.join(base, "view")
files = []
for n in names:
    for f in sorted(os.listdir(view)):
        if f.startswith(n + "-"):
            files.append(os.path.join(view, f))
cols = 3
cw, ch = 420, 110
rows = (len(files) + cols - 1) // cols
sheet = Image.new("RGB", (cols * cw, rows * ch), (20, 20, 20))
d = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    im = Image.open(f).convert("RGB")
    w, h = im.size
    c = im.crop((int(0.80 * w), 0, w, int(0.09 * h))).resize((cw - 6, ch - 16), Image.LANCZOS)
    x, y = (i % cols) * cw + 3, (i // cols) * ch
    sheet.paste(c, (x, y + 14))
    d.text((x, y), os.path.basename(f)[:40], fill=(255, 255, 0))
out = os.path.join(base, "tmp", "r2_corner.jpg")
sheet.save(out, quality=85)
print(out)
