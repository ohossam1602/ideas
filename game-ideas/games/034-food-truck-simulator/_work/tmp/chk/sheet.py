import sys, glob, os
from PIL import Image, ImageDraw
out=sys.argv[1]; nums=sys.argv[2:]
W,H=640,360
files=[]
for n in nums:
    g=sorted(glob.glob("view/%s-*.jpg"%n)) or sorted(glob.glob("view/%s.jpg"%n))
    files.append(g[0])
rows=(len(files)+1)//2
sheet=Image.new("RGB",(W*2,H*rows),"black")
d=ImageDraw.Draw(sheet)
for i,f in enumerate(files):
    im=Image.open(f).convert("RGB"); im.thumbnail((W,H))
    x,y=(i%2)*W,(i//2)*H
    sheet.paste(im,(x,y)); d.rectangle([x,y,x+60,y+16],fill="black"); d.text((x+4,y+3),os.path.basename(f)[:3],fill="yellow")
sheet.save(out,quality=92)
