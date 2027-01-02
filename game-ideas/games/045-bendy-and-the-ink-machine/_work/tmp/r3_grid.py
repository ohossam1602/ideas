import sys,glob
from PIL import Image,ImageDraw
out,nums=sys.argv[1],sys.argv[2:]
W,H=620,400
S=Image.new('RGB',(W*3,(H+18)*((len(nums)+2)//3)));d=ImageDraw.Draw(S)
for i,n in enumerate(nums):
    f=glob.glob('/home/user/gmwork/games/045-bendy-and-the-ink-machine/images/%s-*'%n)[0]
    im=Image.open(f).convert('RGB'); im.thumbnail((W-6,H-4)); x,y=(i%3)*W,(i//3)*(H+18)
    d.text((x+4,y+2),f.split('/')[-1],fill='yellow'); S.paste(im,(x+3,y+16))
S.save(out,quality=88)
