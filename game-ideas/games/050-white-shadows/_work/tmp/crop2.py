from PIL import Image, ImageEnhance, ImageDraw
I=r"D:\Omar Games\games\050-white-shadows\images"
items=[("084-funworld-television-presents",0.46,0.34,0.24,0.36,1.3),("091-mother-holds-white-ravengirl",0.34,0.38,0.22,0.42,1.4),("092-elder-raven-with-staff",0.60,0.38,0.24,0.36,1.5),("093-glade-of-lamp-plants",0.60,0.42,0.20,0.26,1.5),("005-ravengirl-at-the-rod-machine",0.0,0.0,1.0,1.0,1.2),("090-wolf-statue-and-raven-children",0.16,0.0,0.24,0.36,1.8),("046-rat-guard-and-capture",0.2,0.2,0.6,0.7,1.6),("083-rats-at-the-bowl-of-light",0.28,0.44,0.40,0.36,1.7)]
W,H=640,440
sheet=Image.new("RGB",(2*W,4*(H+18)),"black"); d=ImageDraw.Draw(sheet)
for i,(c,x,y,w,h,b) in enumerate(items):
    im=Image.open(f"{I}\\{c}.jpg").convert("RGB"); bw,bh=im.size
    cr=im.crop((int(x*bw),int(y*bh),int((x+w)*bw),int((y+h)*bh)))
    cr=ImageEnhance.Brightness(cr).enhance(b)
    s=min((W-6)/cr.width,(H-4)/cr.height); cr=cr.resize((int(cr.width*s),int(cr.height*s)),Image.LANCZOS)
    px=(i%2)*W; py=(i//2)*(H+18); d.text((px+4,py+2),c,fill="yellow"); sheet.paste(cr,(px,py+16))
sheet.save("crops2.jpg",quality=74); print(sheet.size)
