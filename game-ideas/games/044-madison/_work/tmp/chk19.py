import os,struct,sys
def size(p):
    with open(p,'rb') as f:
        d=f.read()
    i=2
    while i<len(d):
        if d[i]!=0xFF: i+=1; continue
        m=d[i+1]
        if m in (0xC0,0xC1,0xC2,0xC3):
            h,w=struct.unpack('>HH',d[i+5:i+9]); return w,h
        if m in (0xD8,0x01) or 0xD0<=m<=0xD7: i+=2; continue
        L=struct.unpack('>H',d[i+2:i+4])[0]; i+=2+L
    return None
base='D:/Omar Games/games/044-madison/images'
small=[]
import collections
c=collections.Counter()
for n in sorted(os.listdir(base)):
    if n.endswith('.jpg'):
        w,h=size(os.path.join(base,n)); c[(w,h)]+=1
        if w<1280: small.append((n,w,h,os.path.getsize(os.path.join(base,n))))
print(c.most_common())
for s in small: print(s)
