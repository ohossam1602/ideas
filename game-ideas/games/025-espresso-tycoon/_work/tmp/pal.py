import sys
from PIL import Image
d='D:/Omar Games/games/025-espresso-tycoon/images/'
def pal(name,box=None,n=7):
    im=Image.open(d+name).convert('RGB')
    w,h=im.size
    if box: im=im.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h)))
    im.thumbnail((320,320))
    q=im.quantize(colors=n,method=Image.Quantize.MEDIANCUT)
    p=q.getpalette(); c=sorted(q.getcolors(),reverse=True); tot=sum(x[0] for x in c)
    out=[]
    for k,i in c:
        r,g,b=p[3*i:3*i+3]; out.append(f'#{r:02x}{g:02x}{b:02x} {100*k/tot:.0f}%')
    hsv=im.convert('HSV'); s=[x[1] for x in hsv.getdata()]; v=[x[2] for x in hsv.getdata()]
    print(name[:44].ljust(44),'sat',round(sum(s)/len(s)/255,2),'bright',round(sum(v)/len(v)/255,2),' '.join(out))
for a in sys.argv[1:]:
    if ':' in a:
        n,b=a.split(':'); pal(n,[float(x) for x in b.split(',')])
    else: pal(a)
