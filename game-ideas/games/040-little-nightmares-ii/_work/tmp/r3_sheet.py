from PIL import Image
import sys
fs=sys.argv[2:]; W=760
ims=[]
for f in fs:
    im=Image.open(f).convert('RGB'); im=im.resize((W,int(im.height*W/im.width))); ims.append(im)
rows=[ims[i:i+2] for i in range(0,len(ims),2)]
H=sum(max(i.height for i in r) for r in rows)
s=Image.new('RGB',(W*2,H)); y=0
for r in rows:
    x=0
    for i in r: s.paste(i,(x,y)); x+=W
    y+=max(i.height for i in r)
s.save(sys.argv[1],quality=85)
