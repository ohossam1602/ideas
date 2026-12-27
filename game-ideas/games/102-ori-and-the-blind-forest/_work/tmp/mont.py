import sys
from PIL import Image,ImageDraw
out=sys.argv[1]; ids=sys.argv[2:]
W=960;ims=[]
for i in ids:
    p,*box=i.split(':')
    im=Image.open(f'cand/{p}.jpg').convert('RGB')
    if box:
        a=[float(x) for x in box[0].split(',')]; w,h=im.size; im=im.crop((int(a[0]*w),int(a[1]*h),int(a[2]*w),int(a[3]*h)))
    im=im.resize((W,int(im.size[1]*W/im.size[0]))); ImageDraw.Draw(im).text((8,8),p,fill='yellow'); ims.append(im)
rows=[ims[k:k+2] for k in range(0,len(ims),2)]
H=sum(max(x.size[1] for x in r) for r in rows)
o=Image.new('RGB',(W*2,H));y=0
for r in rows:
    for k,x in enumerate(r): o.paste(x,(k*W,y))
    y+=max(x.size[1] for x in r)
o.save(out,quality=80)
