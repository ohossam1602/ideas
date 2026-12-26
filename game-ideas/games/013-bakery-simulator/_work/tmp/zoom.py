from PIL import Image, ImageOps
import json,sys
base='D:/Omar Games/games/013-bakery-simulator/'
d={x['id']:x for x in json.load(open(base+'_work/cand.json',encoding='utf-8'))}
def op(i):
    x=d[i]; p=base+('images/'+x['kept'] if x.get('kept') else f'_work/cand/{i}.jpg')
    im=Image.open(p).convert('RGB'); return im
# (id, box as fractions, scale to width)
jobs=[('c118',(0.86,0.0,1.0,0.20),700),('c003',(0.0,0.25,0.26,0.80),700),('c096',(0.78,0.13,1.0,0.75),700),('c051',(0.73,0.15,1.0,0.75),700)]
out=Image.new('RGB',(1420,1500),'white'); x=y=0; rowh=0
for i,b,w in jobs:
    im=op(i); W,H=im.size
    c=im.crop((int(b[0]*W),int(b[1]*H),int(b[2]*W),int(b[3]*H)))
    h=round(c.height*w/c.width); 
    if h>740: w2=round(w*740/h); c=c.resize((w2,740),Image.LANCZOS)
    else: c=c.resize((w,h),Image.LANCZOS)
    if x+c.width>1420: x=0; y+=rowh+10; rowh=0
    out.paste(c,(x,y)); x+=710; rowh=max(rowh,c.height)
out=out.crop((0,0,1420,min(1500,y+rowh))); out.save(base+'_work/tmp/zoom.jpg',quality=85); print(out.size, [op(j[0]).size for j in jobs])
