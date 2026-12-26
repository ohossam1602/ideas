import sys
from PIL import Image
src, x0, y0, x1, y1, scale, out = sys.argv[1], *map(float, sys.argv[2:7]), sys.argv[7]
im = Image.open(src).convert("RGB")
W, H = im.size
im = im.crop((int(x0*W), int(y0*H), int(x1*W), int(y1*H)))
im = im.resize((int(im.width*scale), int(im.height*scale)), Image.LANCZOS)
im.save(out, quality=88)
print(out, im.size)
