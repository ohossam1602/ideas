import os,glob
from PIL import Image, ImageDraw
root="D:/Omar Games/games/026-garden-life-a-cozy-simulator"
def cand(n):
    return glob.glob(root+"/_work/cand/"+n+".*")[0]
jobs=[
 ("c013",(420,230,660,400)),
 ("c170",(0.17,0.27,0.92,0.80)),
 ("c155",(0.38,0.10,0.60,0.62)),
 ("c152",(0.30,0.25,0.78,0.85)),
 ("c146",(0.62,0.12,1.0,0.75)),
 ("c033x",(0.05,0.05,0.45,0.40)),
]
tiles=[]
for n,b in jobs:
    if n=="c033x":
        p=glob.glob(root+"/images/033-*")[0]
    else:
        p=cand(n)
    im=Image.open(p).convert("RGB")
    w,h=im.size
    if b[2]<=1.0:
        b=(int(b[0]*w),int(b[1]*h),int(b[2]*w),int(b[3]*h))
    c=im.crop(b)
    s=min(760/c.width,430/c.height)
    c=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS)
    t=Image.new("RGB",(770,455),"black"); t.paste(c,(5,22))
    ImageDraw.Draw(t).text((6,4),n+" "+str(im.size),fill="yellow")
    tiles.append(t)
W=Image.new("RGB",(1540,455*3))
for i,t in enumerate(tiles):
    W.paste(t,((i%2)*770,(i//2)*455))
W.save(root+"/_work/tmp/crops1.jpg",quality=85)
print(W.size)
