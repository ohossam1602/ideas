import sys, os
from PIL import Image
base = "D:/Omar Games/games/049-gylt/_work"
def cand(i):
    for f in os.listdir(base + "/cand"):
        if f.startswith(i + "."): return Image.open(base + "/cand/" + f).convert("RGB")
parts = [("c224",(1230,160,1880,690)),("c244",(860,40,1330,480)),("c243",(1720,0,1920,120)),("c236",(640,460,1300,800)),("c242",(700,820,1300,1080)),("c249",(200,320,1000,800))]
W = 760
ims = []
for i, b in parts:
    im = cand(i)
    if im is None: print(i, "missing"); continue
    c = im.crop(b); s = W / c.width
    c = c.resize((W, int(c.height * s)), Image.LANCZOS)
    ims.append(c)
cols = [[], []]; hs = [0, 0]
for c in ims:
    k = 0 if hs[0] <= hs[1] else 1
    cols[k].append((c, hs[k])); hs[k] += c.height + 8
sh = Image.new("RGB", (W * 2 + 8, max(hs)))
for k in (0, 1):
    for c, y in cols[k]: sh.paste(c, (k * (W + 8), y))
sh.save(base + "/view/crops-1.jpg", quality=82); print(sh.size)
