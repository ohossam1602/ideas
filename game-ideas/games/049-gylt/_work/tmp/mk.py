import sys, os
from PIL import Image, ImageDraw, ImageFont
base = "D:/Omar Games/games/049-gylt/_work"
out = sys.argv[1]
ids = sys.argv[2:]
W, H = 780, 440
def load(i):
    for d in ("cand",):
        for f in os.listdir(os.path.join(base, d)):
            if f.startswith(i + ".") or f.startswith(i + "-"):
                return Image.open(os.path.join(base, d, f)).convert("RGB")
    return None
font = ImageFont.load_default()
for n in range(0, len(ids), 6):
    part = ids[n:n+6]
    sheet = Image.new("RGB", (W*2+6, (H+20)*3), (0, 0, 0))
    dr = ImageDraw.Draw(sheet)
    for k, i in enumerate(part):
        im = load(i)
        x = (k % 2) * (W + 6); y = (k // 2) * (H + 20)
        if im is None:
            dr.text((x+4, y+4), i + " missing", fill=(255,0,0), font=font); continue
        dr.text((x+4, y+4), "%s  %dx%d" % (i, im.width, im.height), fill=(255,255,0), font=font)
        im.thumbnail((W, H), Image.LANCZOS)
        sheet.paste(im, (x, y+20))
    p = os.path.join(base, "view", "%s-%d.jpg" % (out, n//6+1))
    sheet.save(p, quality=82)
    print(p)
