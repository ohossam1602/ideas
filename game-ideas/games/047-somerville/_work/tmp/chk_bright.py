import glob, sys
from PIL import Image, ImageStat
sys.stdout.reconfigure(encoding='utf-8')
claims={'004':(3,91),'006':(7,72),'011':(22,8),'016':(37,15),'019':(34,10),'031':(52,3),'042':(8,75),'047':(5,83),'051':(5,90),'057':(33,25),'065':(19,35),'084':(30,5),'089':(43,6)}
for n,(a,b) in claims.items():
    f=glob.glob(f'D:/Omar Games/games/047-somerville/images/{n}-*.jpg')[0]
    im=Image.open(f).convert('RGB'); w,h=im.size
    if abs(w/h-16/9)<0.05:
        bh=int(round(w/2.39)); top=(h-bh)//2; im=im.crop((0,top+3,w,top+bh-3))
    g=im.convert('L')
    mean=ImageStat.Stat(g).mean[0]/255*100
    hist=g.histogram(); tot=sum(hist)
    dk=lambda t: sum(hist[:t])/tot*100
    print(n, w,h, f'claimed avg {a}% black {b}% | mean {mean:.0f}%  <12:{dk(12):.0f} <20:{dk(20):.0f} <32:{dk(32):.0f}')
