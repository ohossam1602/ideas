from PIL import Image
import glob
def share(pat, hexv, tol=14, box=None):
    f=glob.glob('images/'+pat+'*.jpg')[0]
    im=Image.open(f).convert('RGB').resize((480,270))
    if box: im=im.crop(box)
    c=tuple(int(hexv[i:i+2],16) for i in (0,2,4))
    px=list(im.getdata())
    n=sum(1 for p in px if max(abs(p[0]-c[0]),abs(p[1]-c[1]),abs(p[2]-c[2]))<=tol)
    best=min(px,key=lambda p:sum((a-b)**2 for a,b in zip(p,c)))
    print(f[7:40], hexv, 'share %.2f%%'%(100*n/len(px)), 'nearest', '#%02x%02x%02x'%best)
share('001-','7f817c')
share('026-','415d78')
share('001-','7f817c',box=(0,0,480,60))
share('002-','20231f'); share('002-','695e4a'); share('018-','7e7d78'); share('019-','634a38'); share('020-','111416')
share('005-','1c2d3d'); share('061-','9dfc88'); share('038-','5531b5'); share('059-','c07d46')
