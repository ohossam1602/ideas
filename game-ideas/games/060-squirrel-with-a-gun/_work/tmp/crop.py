import sys
from PIL import Image
# crop.py out src x0 y0 x1 y1 (fractions) ... several groups of 5 on one sheet
out=sys.argv[1]; a=sys.argv[2:]
ims=[]
for i in range(0,len(a),5):
    src=a[i]; f=[float(v) for v in a[i+1:i+5]]
    im=Image.open(src).convert('RGB'); w,h=im.size
    c=im.crop((int(f[0]*w),int(f[1]*h),int(f[2]*w),int(f[3]*h)))
    s=760/c.width; c=c.resize((760,int(c.height*s)),Image.LANCZOS); ims.append(c)
H=max(x.height for x in ims); cols=2; rows=(len(ims)+1)//2
sh=Image.new('RGB',(760*cols+8,(H+8)*rows))
for i,c in enumerate(ims): sh.paste(c,((i%2)*768,(i//2)*(H+8)))
sh.save(out,quality=75); print(out,sh.size)
