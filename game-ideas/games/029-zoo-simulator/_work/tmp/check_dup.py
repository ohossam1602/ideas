from PIL import Image
import glob, os
def dh(f):
    im=Image.open(f).convert('L').resize((17,16))
    p=list(im.tobytes())
    return [p[y*17+x]>p[y*17+x+1] for y in range(16) for x in range(16)]
fs=sorted(glob.glob('images/*.jpg'))
H=[(os.path.basename(f),dh(f),Image.open(f).size) for f in fs]
out=[]
for i in range(len(H)):
    for j in range(i+1,len(H)):
        d=sum(a!=b for a,b in zip(H[i][1],H[j][1]))
        if d<40: out.append((d,H[i][0],H[j][0]))
for d,a,b in sorted(out): print(d,a,b)
print('pictures',len(H),'under 1280 wide:',[(n,s) for n,_,s in H if s[0]<1280])
