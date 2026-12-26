# makes one small sheet out of cut-outs: crop.py OUT "file|x0,y0,x1,y1(in % of size)|label" ...
import sys, os
from PIL import Image, ImageDraw
out=sys.argv[1]; items=[]
base=r"D:\Omar Games\games\031-house-builder"
for a in sys.argv[2:]:
    f,box,label=a.split("|")
    p=os.path.join(base,f)
    im=Image.open(p).convert("RGB"); w,h=im.size
    x0,y0,x1,y1=[float(v)/100 for v in box.split(",")]
    c=im.crop((int(x0*w),int(y0*h),int(x1*w),int(y1*h)))
    s=min(620/c.width, 300/c.height); c=c.resize((max(1,int(c.width*s)),max(1,int(c.height*s))),Image.LANCZOS)
    items.append((c,label+f" ({w}x{h})"))
cols=2; rows=(len(items)+1)//2
W=cols*640; H=rows*330
sheet=Image.new("RGB",(W,H),(30,30,30)); d=ImageDraw.Draw(sheet)
for i,(c,l) in enumerate(items):
    x=(i%cols)*640+10; y=(i//cols)*330+20
    sheet.paste(c,(x,y)); d.text((x,y-14),l,fill=(255,255,0))
sheet.save(out,quality=80)
print(out,sheet.size,os.path.getsize(out))
