import sys
from PIL import Image
import statistics, os
D=r'D:\Omar Games\games\023-animal-crossing-new-horizons\images'
def patch(name,pts):
    im=Image.open(os.path.join(D,name)).convert('RGB'); W,H=im.size
    out=[]
    for label,fx,fy in pts:
        x,y=int(fx*W),int(fy*H); r=max(3,W//400)
        px=[im.getpixel((i,j)) for i in range(x-r,x+r) for j in range(y-r,y+r)]
        med=tuple(int(statistics.median([p[k] for p in px])) for k in range(3))
        out.append('%s #%02X%02X%02X'%((label,)+med))
    print(name,'|',', '.join(out))
patch('061-sunny-day-clouds.jpg',[('sky-top',0.12,0.06),('sky-low',0.55,0.62),('cloud',0.60,0.31),('lawn',0.45,0.94),('bush',0.62,0.73),('pine',0.10,0.45),('trunk',0.10,0.80),('cliff',0.93,0.84)])
patch('018-first-tent-on-beach.jpg',[('sand',0.25,0.45),('sea',0.75,0.88),('foam',0.20,0.66),('tent',0.55,0.28),('grass-top',0.10,0.12)])
patch('059-meteor-shower-night.jpg',[('night-sky',0.62,0.12),('lawn-night',0.45,0.94),('bush-night',0.62,0.73)])
patch('053-heavy-rain-dusk.jpg',[('storm-sky',0.62,0.20),('lawn-rain',0.45,0.94)])
patch('056-heavy-snowfall.jpg',[('winter-sky',0.65,0.20),('snow-ground',0.45,0.94),('snow-cap',0.11,0.14)])
patch('024-roost-cafe-with-brewster.jpg',[('counter-wood',0.73,0.76),('wall-tile',0.93,0.15),('lamp',0.36,0.04)])
