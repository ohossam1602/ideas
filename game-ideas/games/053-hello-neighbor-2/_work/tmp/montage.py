import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
fd = Path(r"D:\Omar Games\games\053-hello-neighbor-2")
ps = sorted((fd/"images").glob("*.jpg"))
font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 18)
CW, CH, LB = 780, 440, 26
n = 0
for i in range(0, len(ps), 6):
    six = ps[i:i+6]
    sh = Image.new("RGB", (CW*2+6, (len(six)+1)//2*(CH+LB)), "black")
    dr = ImageDraw.Draw(sh)
    for k, p in enumerate(six):
        with Image.open(p) as im:
            size = im.size
            im = im.convert("RGB")
            im.thumbnail((CW, CH), Image.LANCZOS)
            X, Y = (k % 2)*(CW+6), (k//2)*(CH+LB)
            sh.paste(im, (X+(CW-im.width)//2, Y+LB+(CH-im.height)//2))
        dr.text((X+4, Y+3), f"{p.stem}  {size[0]}x{size[1]}", fill="yellow", font=font)
    n += 1
    out = fd/"_work"/"tmp"/f"kept-{n:02d}.jpg"
    sh.save(out, "JPEG", quality=66, optimize=True)
print(n, "sheets")
