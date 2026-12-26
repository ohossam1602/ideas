import glob,os
from PIL import Image
H={}
for f in sorted(glob.glob('images/*.jpg')):
    im=Image.open(f).convert('L').resize((17,16))
    px=list(im.getdata())
    H[os.path.basename(f)]=[px[y*17+x]<px[y*17+x+1] for y in range(16) for x in range(16)]
k=list(H)
out=[]
for i,a in enumerate(k):
    for b in k[i+1:]:
        d=sum(x!=y for x,y in zip(H[a],H[b]))
        if d<=56: out.append((d,a,b))
for d,a,b in sorted(out)[:15]: print(d,a,b)
print(len(out))
