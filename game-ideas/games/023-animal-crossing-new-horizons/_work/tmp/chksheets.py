import sys, pathlib
from PIL import Image, ImageDraw, ImageFont
fd = pathlib.Path(sys.argv[1]); nums = sys.argv[2].split(',')
files = [next((fd/'images').glob(n+'-*')) for n in nums]
CW, CH, LB = 640, 360, 22
try: font = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 16)
except OSError: font = ImageFont.load_default()
for k in range(0, len(files), 6):
    chunk = files[k:k+6]
    sh = Image.new('RGB', (CW*2+6, ((len(chunk)+1)//2)*(CH+LB)), 'black')
    dr = ImageDraw.Draw(sh)
    for i, p in enumerate(chunk):
        with Image.open(p) as im:
            im = im.convert('RGB'); im.thumbnail((CW, CH), Image.LANCZOS)
            X, Y = (i % 2)*(CW+6), (i//2)*(CH+LB)
            sh.paste(im, (X+(CW-im.width)//2, Y+LB+(CH-im.height)//2))
        dr.text((X+4, Y+2), p.stem, fill='yellow', font=font)
    out = fd/'_work'/'view'/('chk-%d.jpg' % (k//6+1))
    sh.save(out, 'JPEG', quality=68, optimize=True); print(out)
