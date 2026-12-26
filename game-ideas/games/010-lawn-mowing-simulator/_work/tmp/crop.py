import sys
from PIL import Image
src,dst,x0,y0,x1,y1,z=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:8])
im=Image.open(src).convert('RGB').crop((x0,y0,x1,y1)); im=im.resize((im.width*z,im.height*z),Image.LANCZOS)
from PIL import ImageEnhance
im=ImageEnhance.Contrast(im).enhance(1.8); im.save(dst)
print(im.size)
