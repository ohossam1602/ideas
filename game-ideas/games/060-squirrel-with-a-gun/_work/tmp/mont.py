import sys,glob
from PIL import Image,ImageDraw
out=sys.argv[1]; ids=sys.argv[2:]
W,H=940,529
sh=Image.new('RGB',(W*2+6,(H+24)*((len(ids)+1)//2)))
d=ImageDraw.Draw(sh)
for i,c in enumerate(ids):
    f=(glob.glob(f'_work/cand/{c}.*') or glob.glob(f'images/{c}*'))[0]
    im=Image.open(f).convert('RGB'); size=im.size
    im.thumbnail((W,H),Image.LANCZOS)
    x=(i%2)*(W+6); y=(i//2)*(H+24)
    sh.paste(im,(x,y+22)); d.text((x+4,y+4),f'{c} {size[0]}x{size[1]}',fill='white')
sh.save(out,quality=80); print(out,sh.size)
