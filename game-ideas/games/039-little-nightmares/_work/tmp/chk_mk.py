import sys,glob,os
from PIL import Image,ImageDraw
base='D:/Omar Games/games/039-little-nightmares/images/'
out='D:/Omar Games/games/039-little-nightmares/_work/tmp/'+sys.argv[1]
cols=int(sys.argv[2]); W=int(sys.argv[3]); H=int(sys.argv[4])
nums=sys.argv[5:]
rows=(len(nums)+cols-1)//cols
sheet=Image.new('RGB',(cols*W,rows*(H+22)),(60,0,60))
d=ImageDraw.Draw(sheet)
for i,n in enumerate(nums):
    f=sorted(glob.glob(base+n+'-*'))[0]
    im=Image.open(f).convert('RGB')
    im.thumbnail((W,H))
    x=(i%cols)*W; y=(i//cols)*(H+22)
    sheet.paste(im,(x+(W-im.width)//2,y+22+(H-im.height)//2))
    d.text((x+4,y+5),os.path.basename(f),fill=(255,255,0))
sheet.save(out,quality=82)
print(out,sheet.size)
