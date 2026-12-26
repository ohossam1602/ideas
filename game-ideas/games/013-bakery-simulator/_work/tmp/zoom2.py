from PIL import Image, ImageOps, ImageEnhance, ImageFilter
base='D:/Omar Games/games/013-bakery-simulator/_work/'
im=Image.open(base+'cand/c154.jpg').convert('RGB'); print(im.size)
W,H=im.size
c=im.crop((int(.86*W),0,W,int(.19*H))); c=c.resize((c.width*5,c.height*5),Image.LANCZOS)
t=im.crop((int(.895*W),int(.10*H),int(.995*W),int(.16*H))); t=t.resize((t.width*8,t.height*8),Image.LANCZOS)
t=ImageEnhance.Contrast(ImageEnhance.Brightness(t).enhance(1.8)).enhance(1.6)
out=Image.new('RGB',(max(c.width,t.width),c.height+t.height+10),'white'); out.paste(c,(0,0)); out.paste(t,(0,c.height+10))
out.thumbnail((1400,1400)); out.save(base+'tmp/zoom2.jpg',quality=88); print(out.size)
