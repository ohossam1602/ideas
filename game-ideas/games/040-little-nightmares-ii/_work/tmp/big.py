import sys,glob,os
from PIL import Image,ImageDraw,ImageEnhance
name=sys.argv[1]; nums=sys.argv[2:]
W,H=780,500
rows=(len(nums)+1)//2
sheet=Image.new('RGB',(W*2,H*rows),(40,0,40)); d=ImageDraw.Draw(sheet)
for i,n in enumerate(nums):
    f=glob.glob('../../images/'+n+'-*.jpg')[0]
    im=Image.open(f).convert('RGB')
    im=ImageEnhance.Brightness(im).enhance(1.5)
    r=min((W-4)/im.width,(H-22)/im.height)
    im=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
    x,y=(i%2)*W,(i//2)*H
    sheet.paste(im,(x+(W-im.width)//2,y+20))
    d.text((x+4,y+4),os.path.basename(f),fill=(255,255,0))
sheet.save(name,quality=86)
