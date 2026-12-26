from PIL import Image, ImageDraw
import glob
base='D:/Omar Games/games/013-bakery-simulator/images/'
names=['003','004','005','007','008','050','012','009','051','052']
out=Image.new('RGB',(1000,5*190),'white'); d=ImageDraw.Draw(out)
for i,n in enumerate(names):
    p=glob.glob(base+n+'-*.jpg')[0]; im=Image.open(p).convert('RGB'); W,H=im.size
    c=im.crop((int(W*0.62),0,W,int(H*0.22))); w=490; h=round(c.height*w/c.width); c=c.resize((w,h),Image.LANCZOS)
    x=(i%2)*505; y=(i//2)*190; out.paste(c,(x,y)); d.rectangle((x,y,x+30,y+12),fill=(0,0,0)); d.text((x+2,y+1),n,fill=(255,255,0))
out.save('tmp/purse.jpg',quality=80)
