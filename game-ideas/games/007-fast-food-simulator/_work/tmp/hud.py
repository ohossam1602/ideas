from PIL import Image, ImageDraw
import glob, os
ids = '002 005 011 012 014 015 016 019 021 032 054 058 080 102'.split()
strips = []
for i in ids:
    p = glob.glob(f'images/{i}-*.jpg')[0]
    im = Image.open(p).convert('RGB')
    w, h = im.size
    crop = im.crop((int(w*0.62), 0, w, int(h*0.14))).resize((420, int(420*(h*0.14)/(w*0.38))))
    c = Image.new('RGB', (480, crop.size[1]), 'black')
    c.paste(crop, (60, 0)); ImageDraw.Draw(c).text((8, 20), i, fill='white')
    strips.append(c)
cols = 2
H = max(s.size[1] for s in strips)
rows = (len(strips)+1)//cols
sheet = Image.new('RGB', (480*cols, H*rows), 'gray')
for k, s in enumerate(strips):
    sheet.paste(s, ((k%cols)*480, (k//cols)*H))
sheet.save('_work/tmp/hud.jpg', quality=85)
print(sheet.size)
