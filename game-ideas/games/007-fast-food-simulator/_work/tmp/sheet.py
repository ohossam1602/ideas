import sys,glob,os
from PIL import Image,ImageDraw
I="D:/Omar Games/games/007-fast-food-simulator/images/"
O="D:/Omar Games/games/007-fast-food-simulator/_work/tmp/"
nums=sys.argv[2:]; ims=[]
for n in nums:
    p=glob.glob(I+n+"-*.jpg")[0]; im=Image.open(p).convert("RGB"); im.thumbnail((640,400)); ims.append((os.path.basename(p),im))
cols=2; rows=(len(ims)+1)//2
o=Image.new("RGB",(1290,rows*385)); d=ImageDraw.Draw(o)
for i,(n,im) in enumerate(ims):
    x=(i%2)*645; y=(i//2)*385; o.paste(im,(x,y+16)); d.text((x+4,y+2),n,fill="yellow")
o.save(O+sys.argv[1]); print(o.size)
