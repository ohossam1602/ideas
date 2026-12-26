# local measurement of colours in the kept pictures (no network)
import sys, os
from PIL import Image
base = r"D:\Omar Games\games\038-p-t-silent-hills\images"
want = sys.argv[1:]
names = sorted(n for n in os.listdir(base) if n.endswith(".jpg") and n[:3] in want)
for n in names:
    im = Image.open(os.path.join(base, n)).convert("RGB")
    w, h = im.size
    s = im.resize((320, max(1, int(320*h/w))), Image.BOX)
    px = list(s.getdata())
    lum = sorted(0.2126*r+0.7152*g+0.0722*b for r, g, b in px)
    L = len(lum)
    def pc(p): return round(lum[min(L-1, int(L*p))])
    q = s.quantize(colors=6, method=Image.MEDIANCUT, kmeans=3).convert("RGB")
    cols = sorted(q.getcolors(100000), reverse=True)[:6]
    dark = sum(1 for v in lum if v < 26)/L
    out = " ".join("#%02x%02x%02x(%d%%)" % (c[0], c[1], c[2], round(100*k/L)) for k, c in cols)
    print(f"{n[:44]:44s} {w}x{h} lum 10%={pc(.1)} 50%={pc(.5)} 90%={pc(.9)} 99%={pc(.99)} below10%bright={round(dark*100)}% | {out}")
