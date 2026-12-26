import sys
from PIL import Image
src,dst,x0,y0,x1,y1,scale=sys.argv[1],sys.argv[2],*sys.argv[3:8]
im=Image.open(src).convert("RGB")
print(im.size)
im=im.crop((int(x0),int(y0),int(x1),int(y1)))
s=float(scale)
im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
im.save(dst,quality=92)
print(dst,im.size)
