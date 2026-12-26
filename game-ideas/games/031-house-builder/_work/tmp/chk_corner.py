import os, glob, sys
from PIL import Image, ImageDraw

base = r"D:\Omar Games\games\031-house-builder"
if sys.argv[1] == "images":
    files = sorted(glob.glob(os.path.join(base, "images", "*.jpg")))
else:
    files = [os.path.join(base, "_work", "cand", a) for a in sys.argv[1:]]
    files = [f for f in files if os.path.exists(f)]
cols, rows = 5, 10
cw, ch = 260, 62
for s in range((len(files) + cols * rows - 1) // (cols * rows)):
    part = files[s * cols * rows:(s + 1) * cols * rows]
    sheet = Image.new("RGB", (cols * cw, rows * ch), (20, 20, 20))
    d = ImageDraw.Draw(sheet)
    for i, f in enumerate(part):
        im = Image.open(f).convert("RGB")
        w, h = im.size
        c = im.crop((int(0.86 * w), 0, w, int(0.075 * h))).resize((cw - 4, ch - 14), Image.LANCZOS)
        x, y = (i % cols) * cw + 2, (i // cols) * ch
        sheet.paste(c, (x, y + 13))
        d.text((x, y), os.path.basename(f)[:30], fill=(255, 255, 0))
    out = os.path.join(base, "_work", "tmp", "chk_corner_%d.jpg" % (s + 1))
    sheet.save(out, quality=80)
    print(out, os.path.getsize(out))
