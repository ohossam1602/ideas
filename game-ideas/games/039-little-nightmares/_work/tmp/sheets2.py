import os, glob, sys
from PIL import Image, ImageDraw, ImageEnhance
D = r"D:\Omar Games\games\039-little-nightmares"
nums = sys.argv[1].split(",")
files = []
for n in nums:
    m = glob.glob(os.path.join(D, "images", n + "-*.jpg"))
    files.append(m[0])
CW, CH = 800, 450
for s in range(0, len(files), 4):
    sheet = Image.new("RGB", (CW * 2 + 10, CH * 2 + 10), (255, 255, 255))
    for i, f in enumerate(files[s:s + 4]):
        im = Image.open(f).convert("RGB")
        k = min(CW / im.width, CH / im.height)
        im = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))))
        im = im.point(lambda v: int(255 * ((v / 255) ** 0.72)))
        cell = Image.new("RGB", (CW, CH), (90, 90, 90))
        cell.paste(im, ((CW - im.width) // 2, (CH - im.height) // 2))
        d = ImageDraw.Draw(cell)
        d.rectangle([0, 0, 40, 16], fill=(255, 255, 255))
        d.text((4, 3), os.path.basename(f)[:3], fill=(0, 0, 0))
        sheet.paste(cell, ((i % 2) * (CW + 10), (i // 2) * (CH + 10)))
    out = os.path.join(D, "_work", "view", "s%02d.jpg" % (s // 4 + 1))
    sheet.save(out, quality=82)
    print(out)
