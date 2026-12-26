from PIL import Image
import glob,os
def dh(p,s=16):
    im=Image.open(p).convert('L').resize((s+1,s),Image.LANCZOS)
    px=list(im.getdata()); bits=0
    for y in range(s):
        for x in range(s):
            bits=(bits<<1)|(px[y*(s+1)+x]>px[y*(s+1)+x+1])
    return bits
fs=sorted(glob.glob('../../images/*.jpg'))
H={f:dh(f) for f in fs}
res=[]
for i,a in enumerate(fs):
    for b in fs[i+1:]:
        d=bin(H[a]^H[b]).count('1')
        if d<=55: res.append((d,os.path.basename(a),os.path.basename(b)))
res.sort()
print(len(fs))
for r in res[:25]: print(r)
