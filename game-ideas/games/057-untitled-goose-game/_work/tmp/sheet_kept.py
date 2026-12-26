import sys, glob, os
from PIL import Image, ImageDraw
base = r"D:\Omar Games\games\057-untitled-goose-game"
files = sorted(glob.glob(base + r"\images\*.jpg"))
per, cols, tw, th = 9, 3, 520, 300
for s in range(0, len(files), per):
    chunk = files[s:s+per]
    sheet = Image.new("RGB", (cols*tw, ((len(chunk)+cols-1)//cols)*th), "black")
    d = ImageDraw.Draw(sheet)
    for k, f in enumerate(chunk):
        im = Image.open(f).convert("RGB"); im.thumbnail((tw-6, th-18), Image.LANCZOS)
        x, y = (k % cols)*tw, (k//cols)*th
        sheet.paste(im, (x+3, y+16)); d.text((x+4, y+3), os.path.basename(f)[:3], fill="yellow")
    out = base + r"\_work\view\kept-%02d.jpg" % (s//per+1)
    sheet.save(out, quality=68)
print(len(files), "pictures,", (len(files)+per-1)//per, "sheets")
