import sys
from PIL import Image, ImageFilter
# usage: hide.py FILE x0 y0 x1 y1  -> blurs this part of the picture strongly, saves in place
f=sys.argv[1]; box=tuple(int(a) for a in sys.argv[2:6])
im=Image.open(f).convert("RGB")
part=im.crop(box)
w,h=part.size
part=part.resize((max(1,w//24),max(1,h//24)),Image.BILINEAR).resize((w,h),Image.BILINEAR).filter(ImageFilter.GaussianBlur(6))
im.paste(part,box[:2])
im.save(f,quality=93)
print(f,im.size,box)
