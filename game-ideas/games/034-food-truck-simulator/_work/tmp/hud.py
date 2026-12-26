from PIL import Image, ImageDraw
import glob, os, sys
files = sorted(glob.glob('_work/cand/*.jpg')) + sorted(glob.glob('images/*.jpg'))
sel = []
for f in files:
    im = Image.open(f).convert('RGB')
    w, h = im.size
    box = (int(w*0.015), int(h*0.015), int(w*0.125), int(h*0.075))
    px = list(im.crop(box).resize((140, 44)).getdata())
    frac = sum(1 for r, g, b in px if r > 215 and g > 215 and b > 215) / len(px)
    if 0.025 < frac < 0.38:
        sel.append(f)
print(len(files), 'files,', len(sel), 'with a possible clock')
per = 36
for page in range((len(sel) + per - 1) // per):
    part = sel[page*per:(page+1)*per]
    sheet = Image.new('RGB', (1200, 118*((len(part)+2)//3)), (40, 0, 60))
    d = ImageDraw.Draw(sheet)
    for i, f in enumerate(part):
        im = Image.open(f).convert('RGB')
        w, h = im.size
        c = im.crop((0, 0, int(w*0.27), int(h*0.145))).resize((396, 112))
        x, y = (i % 3)*400, (i//3)*118
        sheet.paste(c, (x, y))
        name = os.path.basename(f).split('-')[0].replace('.jpg', '')
        d.rectangle((x+340, y+94, x+396, y+112), fill=(255, 255, 0))
        d.text((x+346, y+97), name, fill=(0, 0, 0))
    sheet.save('_work/tmp/hud%d.png' % page)
    print('_work/tmp/hud%d.png' % page, sheet.size)
