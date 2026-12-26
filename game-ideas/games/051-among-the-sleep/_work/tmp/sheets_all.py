from PIL import Image, ImageDraw
import os
root = "D:/Omar Games/games/051-among-the-sleep/images/"
out = "D:/Omar Games/games/051-among-the-sleep/_work/tmp/"
files = sorted(f for f in os.listdir(root) if f.endswith(".jpg"))
CW, CH, LB = 400, 225, 16
for s in range(0, len(files), 12):
    sheet = Image.new("RGB", (CW * 4, (CH + LB) * 3), (40, 40, 40))
    d = ImageDraw.Draw(sheet)
    for i, f in enumerate(files[s:s + 12]):
        x, y = (i % 4) * CW, (i // 4) * (CH + LB)
        d.text((x + 4, y + 2), f[:-4], fill=(255, 255, 0))
        im = Image.open(root + f).convert("RGB")
        im.thumbnail((CW - 4, CH - 2))
        sheet.paste(im, (x + (CW - im.width) // 2, y + LB + (CH - im.height) // 2))
    sheet.save(out + f"all_{s // 12 + 1}.jpg", quality=80)
    print(out + f"all_{s // 12 + 1}.jpg", files[s][:3], "-", files[min(s + 11, len(files) - 1)][:3])
