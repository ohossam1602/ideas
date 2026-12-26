import sys
from PIL import Image
src,box,out=sys.argv[1],tuple(map(int,sys.argv[2].split(","))),sys.argv[3]
im=Image.open(src).crop(box)
s=max(1,640//max(im.size))
im=im.resize((im.width*s,im.height*s),Image.LANCZOS)
im.save(out,quality=85)
print(Image.open(src).size, im.size)
