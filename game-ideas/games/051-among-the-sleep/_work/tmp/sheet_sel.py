from PIL import Image, ImageDraw
import os, sys
root = "D:/Omar Games/games/051-among-the-sleep/images/"
out = "D:/Omar Games/games/051-among-the-sleep/_work/tmp/" + sys.argv[1]
nums = sys.argv[2].split(",")
files = [next(f for f in os.listdir(root) if f.startswith(n + "-")) for n in nums]
CW, CH, LB, cols = 520, 293, 16, 3
sheet = Image.new("RGB", (CW * cols, (CH + LB) * ((len(files) + cols - 1) // cols)), (40, 40, 40))
d = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    x, y = (i % cols) * CW, (i // cols) * (CH + LB)
    d.text((x + 4, y + 2), f[:-4], fill=(255, 255, 0))
    im = Image.open(root + f).convert("RGB")
    im.thumbnail((CW - 4, CH - 2), Image.LANCZOS)
    sheet.paste(im, (x + (CW - im.width) // 2, y + LB + (CH - im.height) // 2))
sheet.save(out, quality=85)
print(out)
