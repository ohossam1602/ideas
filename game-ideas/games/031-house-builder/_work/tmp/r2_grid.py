import os, sys
from PIL import Image, ImageDraw
img = r"D:\Omar Games\games\031-house-builder\images"
out = r"D:\Omar Games\games\031-house-builder\_work\tmp"
want = sys.argv[1:]
files = [f for n in want for f in sorted(os.listdir(img)) if f.startswith(n + "-")]
cw, ch = 312, 190
cols = 4
for s in range((len(files) + 23) // 24):
    part = files[s*24:(s+1)*24]
    sheet = Image.new("RGB", (cols*cw, ((len(part)+cols-1)//cols)*ch), (20,20,20))
    d = ImageDraw.Draw(sheet)
    for i,f in enumerate(part):
        im = Image.open(os.path.join(img,f)).convert("RGB"); im.thumbnail((cw-4, ch-14))
        x,y = (i%cols)*cw+2, (i//cols)*ch
        sheet.paste(im,(x,y+13)); d.text((x,y), f[:48], fill=(255,255,0))
    p = os.path.join(out, "r2_grid_%d.jpg" % (s+1)); sheet.save(p, quality=75); print(p, os.path.getsize(p))
