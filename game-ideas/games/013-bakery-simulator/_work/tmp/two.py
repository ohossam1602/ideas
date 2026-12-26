from PIL import Image
import glob
base='D:/Omar Games/games/013-bakery-simulator/'
out=Image.new('RGB',(900,640),'white'); x=0
for n in ('041','058'):
    p=glob.glob(base+'images/'+n+'-*.jpg')[0]; im=Image.open(p).convert('RGB'); W,H=im.size
    print(n,W,H)
    c=im.crop((int(W*0.84),int(H*0.30),W,int(H*0.90)))
    w=440; h=round(c.height*w/c.width); c=c.resize((w,h),Image.LANCZOS); out.paste(c,(x,0)); x+=460
out.save(base+'_work/tmp/two.jpg',quality=88)
