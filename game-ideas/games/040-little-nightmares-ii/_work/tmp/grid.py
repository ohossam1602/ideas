import sys,glob
from PIL import Image, ImageDraw, ImageFont
out=sys.argv[1]; cols=int(sys.argv[2]); w=int(sys.argv[3]); nums=sys.argv[4:]
base="D:/Omar Games/games/040-little-nightmares-ii/images/"
h=int(w*9/16)
rows=(len(nums)+cols-1)//cols
s=Image.new('RGB',(cols*w,rows*(h+18)))
d=ImageDraw.Draw(s)
f=ImageFont.truetype("C:/Windows/Fonts/arial.ttf",13)
for i,n in enumerate(nums):
    p=glob.glob(base+n+'-*')[0]
    im=Image.open(p).convert('RGB'); size=im.size; im.thumbnail((w-4,h))
    x=(i%cols)*w; y=(i//cols)*(h+18)
    s.paste(im,(x,y+18))
    d.text((x+3,y+2),p.replace('\\','/').split('/')[-1]+'  %dx%d'%size,fill=(255,255,0),font=f)
s.save(out,quality=82); print(s.size)
