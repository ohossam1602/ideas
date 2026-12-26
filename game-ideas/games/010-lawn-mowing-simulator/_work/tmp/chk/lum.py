import sys
from PIL import Image
def lin(c):
    c/=255; return c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4
src=sys.argv[1]; im=Image.open(src).convert('RGB'); W,H=im.size
for a in sys.argv[2:]:
    name,x0,y0,x1,y1=a.split(':')
    c=im.crop((int(float(x0)*W),int(float(y0)*H),int(float(x1)*W),int(float(y1)*H)))
    px=list(c.getdata()); n=len(px)
    r=sum(p[0] for p in px)/n; g=sum(p[1] for p in px)/n; b=sum(p[2] for p in px)/n
    L=0.2126*lin(r)+0.7152*lin(g)+0.0722*lin(b)
    print(name, '#%02X%02X%02X'%(int(r),int(g),int(b)), 'L=%.3f'%L)
