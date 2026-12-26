# composites of kept pictures: comp.py out.jpg 003 006 ...
import sys,os,glob
from PIL import Image, ImageDraw
root=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
out=sys.argv[1]; nums=sys.argv[2:]
W,H=760,430
cols=2; rows=(len(nums)+1)//2
S=Image.new("RGB",(cols*(W+6),rows*(H+20)),(30,30,30)); d=ImageDraw.Draw(S)
for i,n in enumerate(nums):
    p=glob.glob(os.path.join(root,"images",n+"-*.jpg"))[0]
    im=Image.open(p).convert("RGB"); im.thumbnail((W,H))
    x=(i%cols)*(W+6); y=(i//cols)*(H+20)
    S.paste(im,(x,y+18)); d.text((x+3,y+3),os.path.basename(p),fill=(255,255,0))
S.save(out,quality=78)
print(out,S.size)
