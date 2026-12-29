import sys
from PIL import Image, ImageDraw
out=sys.argv[1]; fs=sys.argv[2:]
W,H=780,440
im=Image.new('RGB',(W*2,(H+20)*((len(fs)+1)//2)))
d=ImageDraw.Draw(im)
for i,f in enumerate(fs):
    p=Image.open(f).convert('RGB'); p.thumbnail((W,H)); x,y=(i%2)*W,(i//2)*(H+20)
    im.paste(p,(x,y+20)); d.text((x+4,y+4),f.split('/')[-1],fill='yellow')
im.save(out,quality=80)
