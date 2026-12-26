import glob,os,json
from PIL import Image
import numpy as np
base='D:/Omar Games/games/013-bakery-simulator/'
res=[]
for p in sorted(glob.glob(base+'images/*.jpg')+glob.glob(base+'_work/cand/*.jpg')):
    im=Image.open(p).convert('RGB'); W,H=im.size
    a=np.asarray(im.crop((int(W*0.86),int(H*0.25),int(W*0.99),int(H*0.75))).resize((60,200)),dtype=int)
    r,g,b=a[...,0],a[...,1],a[...,2]
    cream=((r>205)&(g>200)&(b>180)&(abs(r-g)<22)&(r-b>=4)&(r-b<60)).mean()
    if cream>0.33: res.append((os.path.basename(p)[:28],W,round(float(cream),2)))
print(len(res))
for x in res: print(x[0],end='; ')
