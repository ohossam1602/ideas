from PIL import Image
import glob
def p(n): return glob.glob("images/" + n + "-*")[0]
tiles = []
for n in ("044", "045", "052", "083", "099"):
    im = Image.open(p(n)).convert("RGB")
    if n == "099":
        w, h = im.size
        im = im.crop((int(w*0.55), int(h*0.10), int(w*0.98), int(h*0.90)))
    s = min(800 / im.width, 450 / im.height)
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    t = Image.new("RGB", (800, 450), "white"); t.paste(im, (0, 0)); tiles.append(t)
W = Image.new("RGB", (1600, 1350), "white")
for i, t in enumerate(tiles):
    W.paste(t, ((i % 2) * 800, (i // 2) * 450))
W.save("_work/tmp/tile2.jpg", quality=85)
print("ok")
