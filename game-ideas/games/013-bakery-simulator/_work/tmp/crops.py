from PIL import Image
import os,sys
base='D:/Omar Games/games/013-bakery-simulator/_work/'
out=Image.new('RGB',(1600,1500),'white'); n=0
ids=[a for a in sys.argv[1:]]
for i,a in enumerate(ids):
    p=base+f'cand/{a}.jpg'
    if not os.path.exists(p): print('no',a); continue
    im=Image.open(p).convert('RGB'); W,H=im.size
    h=round(W*9/16); top=(H-h)//2
    im=im.crop((0,top,W,top+h)).resize((1920,1080),Image.LANCZOS)
    c=im.crop((180,140,960,860)).resize((533*1,492),Image.LANCZOS) if False else im.crop((180,140,960,860))
    c=c.resize((790,729),Image.LANCZOS)
    x=(n%2)*800; y=(n//2)*745
    if y+729>out.size[1]:
        new=Image.new('RGB',(1600,y+745),'white'); new.paste(out,(0,0)); out=new
    out.paste(c,(x,y)); n+=1
out=out.crop((0,0,1600,((n+1)//2)*745))
out.save(base+'tmp/recipes.jpg',quality=80); print(out.size)
