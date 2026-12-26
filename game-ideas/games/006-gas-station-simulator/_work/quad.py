import sys, os
from PIL import Image, ImageDraw, ImageFont
base = sys.argv[1]
ids = sys.argv[2:]
out = os.path.join(base, 'quad')
W, H = 960, 540
for i in range(0, len(ids), 4):
    grp = ids[i:i+4]
    sheet = Image.new('RGB', (W*2, H*2), (20, 20, 20))
    d = ImageDraw.Draw(sheet)
    for k, c in enumerate(grp):
        im = Image.open(os.path.join(base, 'cand', c + '.jpg')).convert('RGB')
        size = im.size
        im.thumbnail((W, H))
        x = (k % 2) * W
        y = (k // 2) * H
        sheet.paste(im, (x + (W - im.size[0])//2, y + (H - im.size[1])//2))
        d.rectangle([x, y, x+150, y+22], fill=(0, 0, 0))
        d.text((x+5, y+4), f'{c} {size[0]}x{size[1]}', fill=(255, 255, 0))
    name = f'{ids[i]}_q.jpg'
    sheet.save(os.path.join(out, name), quality=85)
    print(name, grp)
