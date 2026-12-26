import sys, glob, os
from PIL import Image, ImageDraw, ImageFont
# usage: sheet.py out.jpg cols tilew tileh nnn nnn ...
out, cols, tw, th = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
nums = sys.argv[5:]
rows = (len(nums)+cols-1)//cols
im = Image.new("RGB",(cols*tw, rows*(th+20)),(0,0,0))
d = ImageDraw.Draw(im)
f = ImageFont.load_default()
for i,n in enumerate(nums):
    box=None
    if ":" in n:
        n,b=n.split(":"); box=[float(x) for x in b.split(",")]
    p = glob.glob(f"images/{n}-*.jpg")[0]
    a = Image.open(p).convert("RGB")
    if box:
        w,h=a.size; a=a.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h)))
    a.thumbnail((tw-4,th-2), Image.LANCZOS)
    x=(i%cols)*tw; y=(i//cols)*(th+20)
    d.text((x+4,y+4), os.path.basename(p), fill=(255,255,0), font=f)
    im.paste(a,(x+2,y+20))
im.save(out, quality=82)
print(out, im.size)
