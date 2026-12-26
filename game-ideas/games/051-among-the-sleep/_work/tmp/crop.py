import sys
from PIL import Image
src, dst, x0, y0, x1, y1, scale = sys.argv[1], sys.argv[2], *map(float, sys.argv[3:8])
im = Image.open(src).convert("RGB")
w, h = im.size
im = im.crop((int(w*x0), int(h*y0), int(w*x1), int(h*y1)))
im = im.resize((int(im.width*scale), int(im.height*scale)), Image.LANCZOS)
im.save(dst, quality=88)
print(dst, im.size)
