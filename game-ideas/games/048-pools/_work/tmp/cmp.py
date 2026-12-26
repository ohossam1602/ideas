import sys,glob,os
from PIL import Image, ImageDraw
base='D:/Omar Games/games/048-pools/'
out=sys.argv[1]; ids=sys.argv[2:]
W=640;H=370
rows=(len(ids)+1)//2
im=Image.new('RGB',(W*2,H*rows))
d=ImageDraw.Draw(im)
for i,x in enumerate(ids):
    if x.startswith('c'): f=glob.glob(base+'_work/cand/'+x+'.*')[0]
    else: f=glob.glob(base+'images/'+x+'-*')[0]
    p=Image.open(f); sz=p.size
    p.draft('RGB',(W*2,H*2)); p=p.convert('RGB'); p.thumbnail((W,H-14))
    X=(i%2)*W; Y=(i//2)*H
    im.paste(p,(X,Y+14)); d.text((X+4,Y+1),f'{x} {sz} {os.path.basename(f)[:50]}',fill=(255,255,0))
im.save(out,quality=70)
