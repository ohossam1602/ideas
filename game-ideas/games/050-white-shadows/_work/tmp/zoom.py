import sys, glob
from PIL import Image, ImageEnhance, ImageDraw
# usage: zoom.py out.jpg num:x0,y0,x1,y1 ...   (fractions of the picture)
out = sys.argv[1]
cells = []
for spec in sys.argv[2:]:
    num, box = spec.split(":")
    x0, y0, x1, y1 = [float(v) for v in box.split(",")]
    im = Image.open(glob.glob("images/%s-*" % num)[0]).convert("RGB")
    w, h = im.size
    c = im.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1)))
    scale = min(900 / c.width, 700 / c.height)
    c = c.resize((max(1, int(c.width * scale)), max(1, int(c.height * scale))), Image.LANCZOS)
    c = ImageEnhance.Brightness(c).enhance(1.5)
    cells.append((num, c))
cw, ch = 900, 700
cols = 2
rows = (len(cells) + 1) // 2
sheet = Image.new("RGB", (cw * cols, ch * rows), (90, 0, 0))
d = ImageDraw.Draw(sheet)
for i, (num, c) in enumerate(cells):
    x, y = (i % cols) * cw, (i // cols) * ch
    sheet.paste(c, (x, y))
    d.rectangle([x, y, x + 60, y + 24], fill=(150, 0, 0))
    d.text((x + 8, y + 6), num, fill=(255, 255, 255))
sheet.save(out, quality=88)
