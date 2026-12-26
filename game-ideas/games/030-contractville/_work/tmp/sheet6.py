# usage: sheet6.py IMAGEDIR OUTDIR FROM TO  -> contact sheets with 9 kept pictures each (3x3), number written on top
import sys,os
from PIL import Image,ImageDraw,ImageFont
d,o,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
fs=sorted(f for f in os.listdir(d) if f.lower().endswith(".jpg") and a<=int(f[:3])<=b)
W=620; H=int(W*9/16); T=22
try: font=ImageFont.truetype("C:/Windows/Fonts/arial.ttf",16)
except Exception: font=None
for k in range(0,len(fs),9):
    part=fs[k:k+9]
    im=Image.new("RGB",(W*3,(H+T)*((len(part)+2)//3)),"black")
    dr=ImageDraw.Draw(im)
    for i,f in enumerate(part):
        p=Image.open(os.path.join(d,f)).convert("RGB"); s=p.size
        p.thumbnail((W-4,H)); x=(i%3)*W; y=(i//3)*(H+T)
        im.paste(p,(x,y+T)); dr.text((x+4,y+2),f"{f[:-4]}  {s[0]}x{s[1]}",fill="yellow",font=font)
    n=os.path.join(o,"kept-%s-%s.jpg"%(part[0][:3],part[-1][:3])); im.save(n,quality=80); print(n,im.size,os.path.getsize(n))
