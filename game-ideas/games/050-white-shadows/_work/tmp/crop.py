import sys
from PIL import Image, ImageEnhance, ImageDraw
CAND=r"D:\Omar Games\games\050-white-shadows\_work\cand"
items=[("c105",0.52,0.60,0.22,0.22),("c102",0.20,0.53,0.35,0.12),("c125",0.36,0.52,0.26,0.30),("c111",0.05,0.46,0.38,0.44),("c111b",0.64,0.62,0.28,0.24),("c109",0.55,0.22,0.28,0.32),("c109b",0.08,0.20,0.28,0.25),("c118",0.62,0.38,0.38,0.36)]
W,H=640,420
cols=2
rows=(len(items)+1)//2
sheet=Image.new("RGB",(cols*W,rows*(H+18)),"black")
d=ImageDraw.Draw(sheet)
for i,(c,x,y,w,h) in enumerate(items):
    im=Image.open(f"{CAND}\\{c.rstrip('b')}.jpg").convert("RGB")
    bw,bh=im.size
    cr=im.crop((int(x*bw),int(y*bh),int((x+w)*bw),int((y+h)*bh)))
    cr=ImageEnhance.Brightness(cr).enhance(1.8)
    cr.thumbnail((W-6,H-4)) if cr.width>W else None
    s=min((W-6)/cr.width,(H-4)/cr.height)
    cr=cr.resize((int(cr.width*s),int(cr.height*s)))
    px=(i%cols)*W; py=(i//cols)*(H+18)
    d.text((px+4,py+2),c,fill="yellow")
    sheet.paste(cr,(px,py+16))
sheet.save("crops1.jpg",quality=72)
print(sheet.size)
