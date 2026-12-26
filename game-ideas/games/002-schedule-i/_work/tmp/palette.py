import sys,colorsys
from PIL import Image
sys.stdout.reconfigure(encoding='utf-8')
import glob
base='D:/Omar Games/games/002-schedule-i/images/'
for n in ['003','018','068','013','011','105','060','015','009','004','019','027','099','001','034','044','049','010','104','030','058','071','072','070','103','005']:
    p=glob.glob(base+n+'-*')[0]
    im=Image.open(p).convert('RGB'); w,h=im.size
    im=im.crop((0,int(h*.06),w,int(h*.90))).resize((320,150))
    q=im.quantize(8,method=Image.Quantize.MEDIANCUT,kmeans=3).convert('RGB')
    c=sorted(q.getcolors(320*150),reverse=True)
    lum=sum((0.2126*r+0.7152*g+0.0722*b)*k for k,(r,g,b) in c)/(320*150)/255
    print(n,p.split('\\')[-1].split('/')[-1][4:40],'mean light %.2f |'%lum,' '.join('#%02x%02x%02x %d%%'%(r,g,b,round(100*k/48000)) for k,(r,g,b) in c))
