import sys
from PIL import Image
# usage: crop.py out.jpg src x0 y0 x1 y1 width [src x0 y0 x1 y1 width ...]
out=sys.argv[1]; a=sys.argv[2:]; ims=[]
while a:
    src,x0,y0,x1,y1,w=a[:6]; a=a[6:]
    im=Image.open(src).convert("RGB"); W,H=im.size
    c=im.crop((int(float(x0)*W),int(float(y0)*H),int(float(x1)*W),int(float(y1)*H)))
    w=int(w); c=c.resize((w,max(1,int(c.height*w/c.width))),Image.LANCZOS); ims.append(c)
S=Image.new("RGB",(max(c.width for c in ims),sum(c.height+6 for c in ims)),(200,0,0)); y=0
for c in ims: S.paste(c,(0,y)); y+=c.height+6
S.save(out,quality=85); print(S.size)
