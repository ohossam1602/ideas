import os,glob
from PIL import Image, ImageDraw, ImageFont
base="D:/Omar Games/games/017-hotel-renovator/images/"
out="D:/Omar Games/games/017-hotel-renovator/_work/tmp/"
files=sorted(glob.glob(base+"*.jpg"))
W,H,L=520,292,22
try: font=ImageFont.truetype("arial.ttf",18)
except Exception: font=ImageFont.load_default()
for s in range(0,len(files),12):
    group=files[s:s+12]
    canvas=Image.new("RGB",(W*3,(H+L)*4),(0,0,0))
    d=ImageDraw.Draw(canvas)
    for i,f in enumerate(group):
        x=(i%3)*W; y=(i//3)*(H+L)
        im=Image.open(f).convert("RGB"); im.thumbnail((W-4,H))
        canvas.paste(im,(x+(W-im.width)//2,y+L))
        d.text((x+4,y+2),os.path.basename(f)[:-4],fill=(255,255,0),font=font)
    n=s//12+1
    canvas.save(out+f"kept-{n:02d}.jpg",quality=82)
    print(f"kept-{n:02d}.jpg",len(group))
