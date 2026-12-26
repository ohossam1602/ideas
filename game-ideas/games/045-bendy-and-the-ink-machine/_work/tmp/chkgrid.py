import sys, glob, os
from PIL import Image, ImageDraw
base='D:/Omar Games/games/045-bendy-and-the-ink-machine/_work/view/'
out=sys.argv[1]
ids=sys.argv[2:]
cells=[]
for i in ids:
    f=sorted(glob.glob(base+i+'-*.jpg'))
    if not f: continue
    im=Image.open(f[0]).convert('RGB'); im.thumbnail((520,400))
    c=Image.new('RGB',(530,425),(40,0,40)); c.paste(im,(5,22))
    ImageDraw.Draw(c).text((6,6),os.path.basename(f[0])[:70],fill=(255,255,0))
    cells.append(c)
cols=3; rows=(len(cells)+cols-1)//cols
g=Image.new('RGB',(530*cols,425*rows),(0,0,0))
for n,c in enumerate(cells): g.paste(c,(530*(n%cols),425*(n//cols)))
g.save(out,quality=85)
print(len(cells))
