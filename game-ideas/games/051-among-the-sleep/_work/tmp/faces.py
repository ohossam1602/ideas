import sys
from PIL import Image
out = sys.argv[1]
cells = []
for spec in sys.argv[2:]:
    p, a, b, c, d = spec.split("@")
    im = Image.open(p).convert("RGB")
    w, h = im.size
    cr = im.crop((int(float(a)*w), int(float(b)*h), int(float(c)*w), int(float(d)*h)))
    cr.thumbnail((420, 420), Image.LANCZOS) if cr.width > 420 else None
    s = 420 / max(cr.size)
    cr = cr.resize((int(cr.width*s), int(cr.height*s)), Image.LANCZOS)
    cells.append(cr)
W = sum(c.width for c in cells) + 8*(len(cells)-1); H = max(c.height for c in cells)
sheet = Image.new("RGB", (W, H), "white"); x = 0
for c in cells:
    sheet.paste(c, (x, 0)); x += c.width + 8
sheet.save(out, quality=82); print(out, sheet.size)
