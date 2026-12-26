import sys
from PIL import Image
src, x0, y0, x1, y1, out, scale = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6], float(sys.argv[7])
im = Image.open(src).convert('RGB')
W, H = im.size
# coordinates are given for a 1280-wide view; scale them to the real size
k = W / 1280.0
box = (int(x0*k), int(y0*k), int(x1*k), int(y1*k))
c = im.crop(box)
c = c.resize((int((x1-x0)*scale), int((y1-y0)*scale)), Image.LANCZOS)
c.save(out, quality=80)
