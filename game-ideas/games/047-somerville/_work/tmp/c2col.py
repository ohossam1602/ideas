from PIL import Image
import sys, glob, os
base = r"D:/Omar Games/games/047-somerville/images/"
for n in sys.argv[1:]:
    f = glob.glob(base + n + "-*.jpg")[0]
    im = Image.open(f).convert("RGB")
    w, h = im.size
    # drop black bars: rows that are almost entirely black at top and bottom
    g = im.convert("L")
    def dark(y):
        return max(g.crop((0, y, w, y + 1)).getdata()) < 6
    t = 0
    while t < h // 3 and dark(t): t += 1
    b = h
    while b > 2 * h // 3 and dark(b - 1): b -= 1
    c = im.crop((0, t, w, b)).resize((320, int(320 * (b - t) / w)))
    q = c.quantize(colors=8, method=Image.Quantize.MEDIANCUT)
    pal = q.getpalette()
    cnt = sorted(q.getcolors(), reverse=True)
    tot = sum(x for x, _ in cnt)
    cols = ["#%02X%02X%02X %d%%" % (pal[i*3], pal[i*3+1], pal[i*3+2], round(100*x/tot)) for x, i in cnt[:5]]
    L = c.convert("L").getdata()
    avg = sum(L) / len(L) / 255 * 100
    black = sum(1 for v in L if v < 16) / len(L) * 100
    print(os.path.basename(f), "bars", t, h - b, "avg %.0f%%" % avg, "nearly-black %.0f%%" % black, cols)
