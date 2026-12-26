import sys, glob
from PIL import Image, ImageDraw
nums = sys.argv[2:]
ims = []
for n in nums:
    f = glob.glob(f"images/{n}-*")[0]
    im = Image.open(f); im.draft("RGB", (1000, 700)); im = im.convert("RGB"); im.thumbnail((900, 620)); ims.append((n, im))
S = Image.new("RGB", (1800, 1260), (90, 0, 0))
for i, (n, im) in enumerate(ims):
    x, y = (i % 2) * 900, (i // 2) * 630
    S.paste(im, (x, y)); d = ImageDraw.Draw(S); d.rectangle((x, y, x + 60, y + 24), fill=(150, 0, 0)); d.text((x + 8, y + 6), n, fill=(255, 255, 255))
S.save(sys.argv[1], quality=84)
