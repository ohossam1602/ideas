import sys,glob,os
from PIL import Image,ImageDraw
out=sys.argv[1]; cols=int(sys.argv[2]); w=int(sys.argv[3]); ids=sys.argv[4:]
d="D:/Omar Games/games/021-planet-zoo/images/"
ims=[]
for i in ids:
    f=glob.glob(d+i+"-*")[0]; im=Image.open(f).convert("RGB"); h=int(im.height*w/im.width); h=min(h,int(w*0.66)); im=im.resize((w,int(im.height*w/im.width)))
    c=Image.new("RGB",(w,h+16),"white"); c.paste(im.crop((0,0,w,h)),(0,16)); ImageDraw.Draw(c).text((3,2),os.path.basename(f),fill="black"); ims.append(c)
rows=[ims[k:k+cols] for k in range(0,len(ims),cols)]
H=sum(max(c.height for c in r) for r in rows); S=Image.new("RGB",(cols*w,H),"white"); y=0
for r in rows:
    x=0
    for c in r: S.paste(c,(x,y)); x+=w
    y+=max(c.height for c in r)
S.save(out,quality=68); print(out,S.size,os.path.getsize(out)//1024,"KB")
