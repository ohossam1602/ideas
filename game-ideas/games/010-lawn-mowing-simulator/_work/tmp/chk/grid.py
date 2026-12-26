import sys,os,glob
from PIL import Image, ImageDraw
files=sorted(glob.glob('../images/*.jpg'))
W,H=312,176; cols=5; per=25
for s in range(0,len(files),per):
    group=files[s:s+per]; rows=(len(group)+cols-1)//cols
    S=Image.new('RGB',(cols*(W+4),rows*(H+16)),(20,20,20)); d=ImageDraw.Draw(S)
    for i,p in enumerate(group):
        im=Image.open(p).convert('RGB'); im.thumbnail((W,H))
        x=(i%cols)*(W+4); y=(i//cols)*(H+16)
        S.paste(im,(x,y+14)); d.text((x+2,y+1),os.path.basename(p)[:48],fill=(255,255,0))
    S.save('tmp/chk/grid%d.jpg'%(s//per+1),quality=82); print('grid%d'%(s//per+1),S.size)
