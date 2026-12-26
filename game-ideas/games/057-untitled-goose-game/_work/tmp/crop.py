# makes one sheet of crops: crop.py OUT  FILE x0 y0 x1 y1  FILE x0 y0 x1 y1 ...  (fractions 0..1 of the picture)
import sys,glob,os
from PIL import Image, ImageDraw
base=r"D:\Omar Games\games\057-untitled-goose-game"
out=sys.argv[1]; a=sys.argv[2:]
tiles=[]
for i in range(0,len(a),5):
    n=a[i]; x0,y0,x1,y1=map(float,a[i+1:i+5])
    p=glob.glob(base+r"\images\%s-*.jpg"%n) or glob.glob(base+r"\_work\cand\%s.jpg"%n)
    im=Image.open(p[0]).convert("RGB"); w,h=im.size
    c=im.crop((int(x0*w),int(y0*h),int(x1*w),int(y1*h))); c.thumbnail((620,460),Image.LANCZOS)
    if c.width<620 and c.height<460:
        k=min(620/c.width,460/c.height); c=c.resize((int(c.width*k),int(c.height*k)),Image.LANCZOS)
    t=Image.new("RGB",(630,490),"black"); t.paste(c,(5,25)); ImageDraw.Draw(t).text((6,6),os.path.basename(p[0]),fill="yellow"); tiles.append(t)
cols=2; rows=(len(tiles)+1)//2
s=Image.new("RGB",(630*cols,490*rows)); 
for k,t in enumerate(tiles): s.paste(t,(630*(k%cols),490*(k//cols)))
o=base+r"\_work\view\%s.jpg"%out; s.save(o,quality=72); print(o,s.size)
