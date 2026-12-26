import glob, os
from PIL import Image, ImageDraw, ImageFont
fs = sorted(glob.glob("../../images/*.jpg"))
try:
    font = ImageFont.load_default(size=22)
except TypeError:
    font = ImageFont.load_default()
W, H, C, R = 400, 228, 3, 4
for s in range(0, len(fs), C*R):
    sheet = Image.new("RGB", (W*C, H*R), (255, 0, 255))
    d = ImageDraw.Draw(sheet)
    for k, f in enumerate(fs[s:s+C*R]):
        im = Image.open(f).convert("RGB")
        im.thumbnail((W-4, H-4))
        x, y = (k % C)*W, (k//C)*H
        sheet.paste((0,0,0), (x+2, y+2, x+W-2, y+H-2))
        sheet.paste(im, (x+2+(W-4-im.width)//2, y+2+(H-4-im.height)//2))
        d.rectangle((x+2, y+2, x+52, y+28), fill=(255,255,0))
        d.text((x+6, y+3), os.path.basename(f)[:3], fill=(0,0,0), font=font)
    sheet.save("m%d.jpg" % (s//(C*R)+1), quality=80)
print(len(fs), "pictures")
