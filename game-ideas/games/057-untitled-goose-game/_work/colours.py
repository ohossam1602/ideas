import sys, os
from PIL import Image
folder=sys.argv[1]
names=sys.argv[2:]
for n in names:
    f=[x for x in os.listdir(folder) if x.startswith(n)][0]
    im=Image.open(os.path.join(folder,f)).convert('RGB')
    im.thumbnail((480,480))
    q=im.quantize(colors=14,method=Image.Quantize.MEDIANCUT)
    pal=q.getpalette()
    cnt=sorted(q.getcolors(),reverse=True)
    tot=sum(c for c,_ in cnt)
    print(f, im.size)
    print('  '+'  '.join('#%02X%02X%02X %d%%'%(pal[i*3],pal[i*3+1],pal[i*3+2],round(100*c/tot)) for c,i in cnt))
