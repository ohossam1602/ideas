from PIL import Image, ImageDraw
import sys
g='gif/'
items=[('arr-013.png',(250,200,560,450)),('arr-017.png',(250,200,560,450)),('arr-043.png',(250,250,560,450)),('arr-065.png',(250,250,560,450))]
W=620
ims=[]
for n,b in items:
    im=Image.open(g+n).convert('RGB'); print(n,im.size)
    c=im.crop(b); c=c.resize((W,int(c.height*W/c.width)),Image.LANCZOS); d=ImageDraw.Draw(c); d.text((4,4),n,fill='yellow'); ims.append(c)
H=max(i.height for i in ims)
s=Image.new('RGB',(W*2+4,H*2+4))
for k,i in enumerate(ims): s.paste(i,((k%2)*(W+4),(k//2)*(H+4)))
s.save('tmp/lift.jpg',quality=80)
