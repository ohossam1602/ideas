import sys
from PIL import Image

src, x0, y0, x1, y1, out = sys.argv[1], *map(int, sys.argv[2:6]), sys.argv[6]
with Image.open(src) as im:
    im = im.convert("RGB")
    k = im.width / 1280.0
    part = im.crop((int(x0 * k), int(y0 * k), int(x1 * k), int(y1 * k)))
    part = part.resize(((x1 - x0) * 3, (y1 - y0) * 3), Image.LANCZOS)
    part.thumbnail((900, 900), Image.LANCZOS)
    part.save(out, "JPEG", quality=75)
print(out)
