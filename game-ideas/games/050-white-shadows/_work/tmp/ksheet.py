import sys, glob, os
from PIL import Image, ImageDraw
base = r"D:\Omar Games\games\050-white-shadows\images"
out = r"D:\Omar Games\games\050-white-shadows\_work\tmp"
name = sys.argv[1]; nums = sys.argv[2:]
W, H = 640, 360
rows = (len(nums) + 1) // 2
sheet = Image.new("RGB", (W * 2, H * rows), (90, 0, 0))
for i, n in enumerate(nums):
    f = glob.glob(os.path.join(base, n + "-*.jpg"))[0]
    im = Image.open(f).convert("L").convert("RGB")
    im.thumbnail((W - 4, H - 4))
    x, y = (i % 2) * W, (i // 2) * H
    sheet.paste(im, (x + 2, y + 2))
    d = ImageDraw.Draw(sheet)
    d.rectangle([x + 2, y + 2, x + 46, y + 20], fill=(150, 0, 0))
    d.text((x + 8, y + 5), n, fill=(255, 255, 255))
sheet.save(os.path.join(out, name + ".jpg"), quality=72)
print(os.path.join(out, name + ".jpg"))
