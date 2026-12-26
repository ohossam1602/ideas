import glob,os
from PIL import Image
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view as sw
base='D:/Omar Games/games/013-bakery-simulator/'
def load(p,W=640):
    im=Image.open(p).convert('L'); w,h=im.size
    return np.asarray(im.resize((W,int(h*W/w))),dtype=float)
t=load(base+'_work/cand/c141.jpg')
H,W=t.shape; tp=t[int(H*0.90):int(H*0.965), int(W*0.79):int(W*0.90)]
tp=tp-tp.mean(); tp/=np.sqrt((tp*tp).sum())
res=[]
for p in glob.glob(base+'_work/cand/*.jpg')+glob.glob(base+'images/*.jpg'):
    a=load(p); h,w=a.shape
    reg=a[int(h*0.70):,int(w*0.70):]
    if reg.shape[0]<tp.shape[0] or reg.shape[1]<tp.shape[1]: continue
    v=sw(reg,tp.shape)
    m=v.mean(axis=(2,3),keepdims=True); d=v-m
    s=np.sqrt((d*d).sum(axis=(2,3))); s[s==0]=1e9
    c=(d*tp).sum(axis=(2,3))/s
    res.append((float(c.max()),os.path.basename(p)))
for s,n in sorted(res,reverse=True)[:16]: print(round(s,2),n,end='; ')
