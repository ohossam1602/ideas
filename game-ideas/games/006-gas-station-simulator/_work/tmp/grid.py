import os,glob
from PIL import Image,ImageDraw,ImageFont
files=sorted(glob.glob('images/*.jpg'))
W,H=512,288
try: font=ImageFont.truetype('arialbd.ttf',30)
except: font=ImageFont.load_default()
n=0
for i in range(0,len(files),9):
    n+=1
    g=Image.new('RGB',(W*3,H*3),(40,40,40))
    for k,f in enumerate(files[i:i+9]):
        im=Image.open(f).convert('RGB'); im.thumbnail((W,H))
        x,y=(k%3)*W,(k//3)*H
        g.paste(im,(x+(W-im.width)//2,y+(H-im.height)//2))
        d=ImageDraw.Draw(g); num=os.path.basename(f)[:3]
        d.rectangle([x,y,x+62,y+36],fill=(255,255,0)); d.text((x+4,y+2),num,fill=(0,0,0),font=font)
    g.save(f'_work/tmp/grid-{n:02d}.jpg',quality=80)
print(n)
