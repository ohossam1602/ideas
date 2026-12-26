import glob,os
from PIL import Image,ImageDraw
fs=sorted(glob.glob('../cand/*.jpg')+glob.glob('../cand/*.png'))
W,H,C=240,135,8
rows=(len(fs)+C-1)//C
sheet=Image.new('RGB',(W*C,(H+14)*rows),'black')
d=ImageDraw.Draw(sheet)
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB'); im.thumbnail((W,H))
    x,y=(i%C)*W,(i//C)*(H+14)
    sheet.paste(im,(x,y+14)); d.text((x+2,y+2),os.path.basename(f),fill='yellow')
sheet.save('chk_cand.jpg',quality=85)
print(len(fs))
