# sample.py OUT.jpg num num ... : contact sheet of kept pictures with their file names
import sys,glob,os
from PIL import Image,ImageDraw
b='D:/Omar Games/games/029-zoo-simulator/images/'
out=sys.argv[1]; nums=sys.argv[2:]
for f in sorted(glob.glob(b+'*.*')):
    if f.endswith('.md'): continue
    w,h=Image.open(f).size
    if w<1280: print('small',os.path.basename(f),w,h)
tiles=[]
for n in nums:
    f=glob.glob(b+n+'-*')[0]; im=Image.open(f).convert('RGB'); im.thumbnail((640,360))
    t=Image.new('RGB',(640,384),(20,20,20)); t.paste(im,((640-im.width)//2,0)); ImageDraw.Draw(t).text((6,364),os.path.basename(f),fill=(255,255,255)); tiles.append(t)
rows=(len(tiles)+2)//3
o=Image.new('RGB',(1920,384*rows))
for i,t in enumerate(tiles): o.paste(t,((i%3)*640,(i//3)*384))
o.save(out,quality=88); print(o.size)
