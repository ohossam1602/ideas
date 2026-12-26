import sys,os,glob
from PIL import Image,ImageDraw
nums=sys.argv[1].split(",")
files=[glob.glob("images/%s-*.jpg"%n)[0] for n in nums]
W,H=640,360; cols=2; rows=(len(files)+1)//2
sheet=Image.new("RGB",(W*cols,H*rows),(0,0,0))
for i,f in enumerate(files):
    im=Image.open(f).convert("RGB"); im.thumbnail((W,H))
    x,y=(i%cols)*W,(i//cols)*H
    sheet.paste(im,(x,y))
    d=ImageDraw.Draw(sheet); d.rectangle([x,y,x+44,y+22],fill=(255,255,255)); d.text((x+6,y+5),nums[i],fill=(0,0,0))
sheet.save("_work/view/sheet-check.jpg",quality=80)
print("ok")
