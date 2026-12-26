import os,sys
from PIL import Image
d=sys.argv[1]
def dh(p,n=16):
    im=Image.open(p); im.draft('L',(256,256)); im=im.convert('L').resize((n+1,n),Image.BILINEAR)
    px=list(im.getdata()); bits=0
    for y in range(n):
        for x in range(n):
            bits=(bits<<1)|(px[y*(n+1)+x]>px[y*(n+1)+x+1])
    return bits
fs=sorted(f for f in os.listdir(d) if f.lower().endswith(('.jpg','.jpeg','.png','.webp')))
h={f:dh(os.path.join(d,f)) for f in fs}
pairs=[]
for i,a in enumerate(fs):
    for b in fs[i+1:]:
        dist=bin(h[a]^h[b]).count('1')
        if dist<=40: pairs.append((dist,a,b))
print(len(fs),'files; close pairs:')
for p in sorted(pairs)[:15]: print(p)
