import glob,os
from PIL import Image
import numpy as np
base='D:/Omar Games/games/013-bakery-simulator/'
def reg(p):
    im=Image.open(p).convert('L'); w,h=im.size
    return np.asarray(im.crop((int(w*0.90),int(h*0.90),int(w*0.985),int(h*0.99))).resize((48,32)),dtype=float)
def norm(a):
    a=a-a.mean(); s=np.sqrt((a*a).sum()); return a/s if s else a
t=norm(reg(base+'images/002-loading-screen-bread-basket.jpg'))
res=[]
for p in glob.glob(base+'_work/cand/*.jpg')+glob.glob(base+'images/*.jpg'):
    try: res.append((float((norm(reg(p))*t).sum()),os.path.basename(p)))
    except Exception as e: pass
for s,n in sorted(res,reverse=True)[:14]: print(round(s,2),n)
