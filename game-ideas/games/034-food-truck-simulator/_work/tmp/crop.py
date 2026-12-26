import sys
from PIL import Image
# usage: crop.py source out x1 y1 x2 y2 scale   (coordinates in source pixels)
src,out=sys.argv[1],sys.argv[2]
x1,y1,x2,y2=map(int,sys.argv[3:7]); s=float(sys.argv[7])
im=Image.open(src).convert('RGB')
c=im.crop((x1,y1,x2,y2))
c=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS)
c.save(out,quality=80)
print(im.size,c.size)
