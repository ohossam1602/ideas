import sys,glob
from PIL import Image, ImageDraw
I='../images/'
ids=sys.argv[2:]; W=940
cells=[]
for n in ids:
    f=glob.glob(I+n+'-*')[0]; im=Image.open(f).convert('RGB'); c=im.resize((W,int(im.height*W/im.width)),Image.LANCZOS)
    d=ImageDraw.Draw(c); d.rectangle((0,0,40,14),fill='black'); d.text((3,2),n,fill='yellow'); cells.append(c)
h=max(c.height for c in cells); rows=(len(cells)+1)//2
s=Image.new('RGB',(W*2+6,rows*(h+6)),'white')
for k,c in enumerate(cells): s.paste(c,((k%2)*(W+6),(k//2)*(h+6)))
s.save(sys.argv[1],quality=80); print(s.size)
