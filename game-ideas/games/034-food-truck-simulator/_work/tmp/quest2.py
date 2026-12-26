from PIL import Image, ImageDraw
import glob, os
seen = set('c005 c007 c038 c070 c079 c123 c132 c147 c148 c149 c193 020 022 023 024 025 032 036 041 046 047 049 051 052 053 056 057 065 070 075 078 083 088 093 098 099 c050 c139 c171'.split())
files = sorted(glob.glob('_work/cand/*.jpg')) + sorted(glob.glob('images/*.jpg'))
sel = []
for f in files:
    k = os.path.basename(f).split('-')[0].replace('.jpg', '')
    if k in seen or (k.startswith('c') and k >= 'c174'): continue
    im = Image.open(f).convert('RGB'); w, h = im.size
    reg = im.crop((int(w*0.68), int(h*0.075), int(w*0.99), int(h*0.22))).resize((320, 80))
    px = list(reg.getdata())
    orange = sum(1 for r, g, b in px if r > 190 and 110 < g < 225 and b < 110 and r - b > 110) / len(px)
    white = sum(1 for r, g, b in px if r > 205 and g > 205 and b > 205) / len(px)
    if 0.008 < orange < 0.2 and 0.01 < white < 0.35:
        sel.append(f)
print(len(sel))
S = Image.new('RGB', (1540, 134*((len(sel)+3)//4)), (40, 0, 60)); d = ImageDraw.Draw(S)
for i, f in enumerate(sel[:40]):
    im = Image.open(f).convert('RGB'); w, h = im.size
    c = im.crop((int(w*0.68), int(h*0.075), int(w*0.99), int(h*0.23))).resize((380, 104))
    x, y = (i % 4)*385, (i//4)*134; S.paste(c, (x, y))
    d.rectangle((x, y+104, x+60, y+120), fill=(255, 255, 0)); d.text((x+4, y+107), os.path.basename(f).split('-')[0].replace('.jpg', ''), fill=(0, 0, 0))
S.crop((0, 0, 1540, 134*((min(len(sel), 40)+3)//4))).save('_work/tmp/quest2.png')
