import sys, os, warnings
warnings.filterwarnings('ignore')
from PIL import Image
base = sys.argv[1]
pairs = {
 '061-stiga-gazebo-two-thirds-done.jpg': ((100,760,700,1000),(100,350,700,480),'PS5 sun'),
 '076-dusk-mowing-knight.jpg': ((100,500,600,800),(1200,600,1600,900),'dusk'),
 '060-last-island-of-tall-grass.jpg': ((700,430,1100,560),(1300,600,1800,780),'haze'),
 '069-stripes-in-walled-garden.jpg': ((60,650,360,760),(1100,600,1210,900),'shop picture, light stripe'),
 '040-heritage-park-bandstand.jpg': ((1650,700,1880,900),(700,850,1200,1000),'2025'),
 '023-royal-stones-pc.jpg': ((50,450,600,650),(100,820,600,1000),'PC'),
 '024-royal-stones-switch.jpg': ((50,590,700,680),(50,780,700,1000),'Switch'),
}
def lin(c):
    c/=255
    return c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
def L(p): return 0.2126*lin(p[0])+0.7152*lin(p[1])+0.0722*lin(p[2])
for n,(u,c,t) in pairs.items():
    im=Image.open(os.path.join(base,n)).convert('RGB')
    out=[]
    for b in (u,c):
        px=list(im.crop(b).getdata()); m=tuple(sum(p[i] for p in px)/len(px) for i in range(3)); out.append(m)
    a,b=L(out[0]),L(out[1]); r=(max(a,b)+.05)/(min(a,b)+.05)
    print(f"{n[:3]} {t:28} uncut #{int(out[0][0]):02X}{int(out[0][1]):02X}{int(out[0][2]):02X} cut #{int(out[1][0]):02X}{int(out[1][1]):02X}{int(out[1][2]):02X}  contrast {r:.2f}:1")
