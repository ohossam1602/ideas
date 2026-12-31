import sys
from PIL import Image,ImageDraw
b="/home/claude/gmwork/games/069-gang-beasts/_work/view/"
ids=sys.argv[2:]
W,H=760,430
im=Image.new("RGB",(W*2,H*3))
d=ImageDraw.Draw(im)
for i,x in enumerate(ids):
    p=Image.open(b+x+".jpg").convert("RGB");p.thumbnail((W-4,H-4))
    o=((i%2)*W,(i//2)*H);im.paste(p,o);d.text((o[0]+5,o[1]+5),x,fill="red")
im.save("/home/claude/gmwork/games/069-gang-beasts/_work/tmp/"+sys.argv[1]+".jpg",quality=80)
