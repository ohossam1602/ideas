import sys, glob, os
from PIL import Image
sys.stdout.reconfigure(encoding="utf-8")
view = "D:/Omar Games/games/021-planet-zoo/_work/view/"
checks = {
 "004": ["48503f","576854","b5d4e6"], "063": ["48503f","576854","b5d4e6"],
 "010": ["dcb585","a37758","3d382d","d5e4ec"],
 "012": ["d29d68","7b5844"],
 "008": ["c8cfd8","a7b8c9","61504d"], "009": ["c8cfd8","a7b8c9","61504d"],
 "011": ["355052","5b787d","d9e2e8"],
 "005": ["061042","0f39a3"],
 "015": ["3e1e0e","cf874e","f8bc70"],
 "067": ["323336","908e9b"],
}
for num, cols in checks.items():
    f = glob.glob(view + num + "-*.jpg")
    if not f:
        print(num, "no view copy"); continue
    im = Image.open(f[0]).convert("RGB").resize((160, 90))
    px = list(im.getdata())
    out = []
    for h in cols:
        t = tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
        near = sum(1 for p in px if sum((a-b)**2 for a, b in zip(p, t)) <= 28**2)
        out.append(f"#{h}:{100*near/len(px):.1f}%")
    q = im.quantize(colors=6, method=Image.MEDIANCUT).convert("RGB")
    top = sorted(q.getcolors(160*90), reverse=True)[:6]
    out.append("| dominant " + " ".join("#%02x%02x%02x(%d%%)" % (c[0], c[1], c[2], round(100*n/len(px))) for n, c in top))
    print(num, *out)
