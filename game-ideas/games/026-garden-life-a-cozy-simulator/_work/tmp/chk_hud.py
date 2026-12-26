# tiles the top-left quest area of every candidate and kept picture
from PIL import Image, ImageDraw
import glob, os
base = 'D:/Omar Games/games/026-garden-life-a-cozy-simulator'
files = sorted(glob.glob(base + '/images/*.jpg')) + sorted(glob.glob(base + '/_work/cand/*.jpg'))
TW, TH = 360, 88
tiles = []
for f in files:
    im = Image.open(f).convert('RGB')
    w, h = im.size
    if w < h:            # portrait pictures carry no HUD
        continue
    c = im.crop((0, int(h*0.11), int(w*0.36), int(h*0.27))).resize((TW, TH), Image.LANCZOS)
    tiles.append((os.path.basename(f)[:28], c))
per = 60
for k in range(0, len(tiles), per):
    part = tiles[k:k+per]
    cols = 4
    rows = (len(part)+cols-1)//cols
    sheet = Image.new('RGB', (cols*TW, rows*(TH+13)), (0, 0, 0))
    d = ImageDraw.Draw(sheet)
    for i, (name, c) in enumerate(part):
        x, y = (i % cols)*TW, (i//cols)*(TH+13)
        d.text((x+2, y+1), name, fill=(255, 255, 0))
        sheet.paste(c, (x, y+13))
    sheet.save(f'{base}/_work/tmp/chk_hud{k//per+1}.jpg', quality=80)
print(len(tiles), (len(tiles)+per-1)//per)
