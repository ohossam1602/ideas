import sys,glob,os
from PIL import Image,ImageDraw
out=sys.argv[1]; ids=sys.argv[2:]
cell=(640,380); cols=2; rows=(len(ids)+1)//2
S=Image.new('RGB',(cell[0]*cols,cell[1]*rows),(40,40,40))
for i,n in enumerate(ids):
    p=glob.glob(f'images/{n}-*.jpg')[0]
    im=Image.open(p).convert('RGB'); im.thumbnail((636,360))
    x,y=(i%cols)*cell[0],(i//cols)*cell[1]
    S.paste(im,(x+2,y+18))
    ImageDraw.Draw(S).text((x+4,y+4),os.path.basename(p)+f'  {Image.open(p).size}',fill=(255,255,0))
S.save(out,quality=80)
print(out,S.size)
