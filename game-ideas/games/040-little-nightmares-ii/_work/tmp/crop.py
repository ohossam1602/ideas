import sys,glob
from PIL import Image,ImageDraw,ImageEnhance
out=sys.argv[1]; specs=sys.argv[2:]
tiles=[]
for s in specs:
    n,x0,y0,x1,y1=s.split(':')
    f=glob.glob('../../images/'+n+'-*.jpg')[0]
    im=Image.open(f).convert('RGB'); w,h=im.size
    c=im.crop((int(w*float(x0)),int(h*float(y0)),int(w*float(x1)),int(h*float(y1))))
    c=ImageEnhance.Brightness(c).enhance(1.6)
    r=500/c.height; c=c.resize((int(c.width*r),500),Image.LANCZOS)
    tiles.append((n+' %dx%d'%(w,h),c))
W=sum(t[1].width for t in tiles)+8*len(tiles)
sheet=Image.new('RGB',(W,524),(40,0,40)); d=ImageDraw.Draw(sheet); x=0
for n,c in tiles:
    sheet.paste(c,(x,22)); d.text((x+4,4),n,fill=(255,255,0)); x+=c.width+8
sheet.save(out,quality=88)
