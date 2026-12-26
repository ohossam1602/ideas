from PIL import Image, ImageDraw
def c(n,box,w=760):
    im=Image.open(n).convert('RGB'); print(n,im.size); x=im.crop(box); x=x.resize((w,int(x.height*w/x.width)),Image.LANCZOS); return x
a=c('cand/c033.jpg',(0,0,470,1080),380)
b=c('cand/c034.jpg',(0,0,480,820),380)
d=c('cand/c038.jpg',(1540,360,1916,760),520)
e=c('cand/c039.jpg',(560,200,1320,900),760)
f=c('cand/c039.jpg',(0,980,420,1080),760)
H=max(a.height,b.height,d.height+f.height+8,e.height)
s=Image.new('RGB',(380+380+520+760+16,H))
s.paste(a,(0,0)); s.paste(b,(384,0)); s.paste(d,(768,0)); s.paste(e,(1292,0)); s.paste(f.resize((520,int(f.height*520/760))),(768,d.height+8))
s.save('tmp/left.jpg',quality=80); print(s.size)
