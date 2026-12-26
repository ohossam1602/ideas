from PIL import Image, ImageDraw
import glob, os
files = sorted(glob.glob('_work/cand/*.jpg')) + sorted(glob.glob('images/*.jpg'))
sel = []
for f in files:
    im = Image.open(f).convert('RGB'); w, h = im.size
    reg = im.crop((int(w*0.70), int(h*0.10), int(w*0.985), int(h*0.17))).resize((200, 40))
    px = list(reg.getdata())
    frac = sum(1 for r, g, b in px if r > 200 and 90 < g < 215 and b < 100) / len(px)
    if 0.02 < frac < 0.30:
        sel.append(f)
print(len(sel))
per = 40
for page in range((len(sel) + per - 1) // per):
    part = sel[page*per:(page+1)*per]
    sheet = Image.new('RGB', (1540, 134*((len(part)+3)//4)), (40, 0, 60)); d = ImageDraw.Draw(sheet)
    for i, f in enumerate(part):
        im = Image.open(f).convert('RGB'); w, h = im.size
        c = im.crop((int(w*0.68), int(h*0.09), int(w*0.99), int(h*0.245))).resize((380, 104))
        x, y = (i % 4)*385, (i//4)*134
        sheet.paste(c, (x, y))
        d.rectangle((x, y+104, x+60, y+120), fill=(255, 255, 0))
        d.text((x+4, y+107), os.path.basename(f).split('-')[0].replace('.jpg', ''), fill=(0, 0, 0))
    sheet.save('_work/tmp/quest%d.png' % page); print('_work/tmp/quest%d.png' % page, sheet.size)
