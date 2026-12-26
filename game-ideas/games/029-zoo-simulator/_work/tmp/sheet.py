import sys,glob,os
from PIL import Image,ImageDraw,ImageFont
src,out=sys.argv[1],sys.argv[2]
want=sys.argv[3].split(',')
files={os.path.basename(p)[:3]:p for p in glob.glob(src+'/*.jpg')}
W,H,L=640,360,22
try: f=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',15)
except Exception: f=None
n=0
for i in range(0,len(want),9):
    part=want[i:i+9]
    rows=(len(part)+2)//3
    s=Image.new('RGB',(W*3,(H+L)*rows),(0,0,0)); d=ImageDraw.Draw(s)
    for k,w in enumerate(part):
        im=Image.open(files[w]).convert('RGB'); im.thumbnail((W-4,H))
        x,y=(k%3)*W,(k//3)*(H+L)
        d.text((x+4,y+2),os.path.basename(files[w])[:-4],fill=(255,255,0),font=f)
        s.paste(im,(x+2,y+L))
    n+=1; s.save(f'{out}/my-{n}.jpg',quality=72)
print(n)
