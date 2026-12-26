import sys,glob,os
from PIL import Image,ImageDraw
ids=sys.argv[1].split(',');out=sys.argv[2];cols=int(sys.argv[3]);W=int(sys.argv[4]);H=W*9//16
files=[glob.glob(f'../images/{i}-*.jpg')[0] for i in ids]
rows=(len(files)+cols-1)//cols
S=Image.new('RGB',(cols*W,rows*(H+18)),'black');d=ImageDraw.Draw(S)
for k,f in enumerate(files):
    im=Image.open(f).convert('RGB');im.thumbnail((W,H))
    x=(k%cols)*W;y=(k//cols)*(H+18);d.text((x+3,y+3),os.path.basename(f),fill='yellow');S.paste(im,(x,y+18))
S.save(out,quality=85);print(out)
