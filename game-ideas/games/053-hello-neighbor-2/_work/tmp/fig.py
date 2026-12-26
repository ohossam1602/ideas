from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import sys, glob
fd = Path(r"D:\Omar Games\games\053-hello-neighbor-2")
names = sys.argv[2:]
font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 18)
CW, CH, LB = 430, 260, 20
rows = (len(names)+3)//4
sh = Image.new("RGB", (CW*4+12, rows*(CH+LB)), "black")
dr = ImageDraw.Draw(sh)
for k, n in enumerate(names):
    p = sorted((fd/"images").glob(n+"-*.jpg"))[0]
    with Image.open(p) as im:
        im = im.convert("RGB"); im.thumbnail((CW, CH), Image.LANCZOS)
        X, Y = (k % 4)*(CW+4), (k//4)*(CH+LB)
        sh.paste(im, (X+(CW-im.width)//2, Y+LB))
    dr.text((X+4, Y+1), p.stem, fill="yellow", font=font)
sh.save(fd/"_work"/"tmp"/sys.argv[1], "JPEG", quality=70, optimize=True)
