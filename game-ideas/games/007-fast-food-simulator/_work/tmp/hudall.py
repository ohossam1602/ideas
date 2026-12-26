import glob,os,sys
from PIL import Image,ImageDraw
I="D:/Omar Games/games/007-fast-food-simulator/images/"
O="D:/Omar Games/games/007-fast-food-simulator/_work/tmp/"
ps=sorted(glob.glob(I+"*.jpg"))
W,H=560,96
def sheet(ps,out):
    cols=3; rows=(len(ps)+cols-1)//cols
    o=Image.new("RGB",(cols*(W+6),rows*(H+18)),(20,20,20)); d=ImageDraw.Draw(o)
    for i,p in enumerate(ps):
        im=Image.open(p).convert("RGB"); w,h=im.size
        c=im.crop((int(w*0.64),0,w,int(w*0.36*H/W)))
        c=c.resize((W,H),Image.LANCZOS)
        x=(i%cols)*(W+6); y=(i//cols)*(H+18)
        o.paste(c,(x,y+16)); d.text((x+4,y+2),os.path.basename(p)[:60],fill="yellow")
    o.save(O+out,quality=80); print(out,o.size)
sheet(ps[:51],"hud1.jpg"); sheet(ps[51:],"hud2.jpg")
