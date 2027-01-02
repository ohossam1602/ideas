from PIL import Image, ImageDraw
import sys
B='/home/user/gmwork/games/046-bramble-the-mountain-king/_work/view/'
import os
fs=sys.argv[2:]
W=780;H=440
im=Image.new('RGB',(W*2,(H+22)*((len(fs)+1)//2)))
dr=ImageDraw.Draw(im)
for i,f in enumerate(fs):
    p=[x for x in os.listdir(B) if x.startswith(f+'-')][0]
    a=Image.open(B+p).convert('RGB'); a.thumbnail((W,H))
    x,y=(i%2)*W,(i//2)*(H+22)
    im.paste(a,(x,y+22)); dr.text((x+4,y+4),p,fill='yellow')
im.save(sys.argv[1],quality=80)
