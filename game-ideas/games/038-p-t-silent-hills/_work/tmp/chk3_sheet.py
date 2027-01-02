from PIL import Image, ImageDraw
import glob
B='/home/user/gmwork/games/038-p-t-silent-hills/'
n=['009','016','032','039','044','053','061','081','088']
W,H=620,350
o=Image.new('RGB',(W*3,(H+20)*3))
d=ImageDraw.Draw(o)
for i,k in enumerate(n):
    f=glob.glob(B+'images/'+k+'-*')[0]
    im=Image.open(f).convert('RGB'); s=im.size; im.thumbnail((W,H))
    x,y=(i%3)*W,(i//3)*(H+20)
    d.text((x+4,y+4),f.split('/')[-1]+' %dx%d'%s,fill='yellow'); o.paste(im,(x,y+20))
o.save(B+'_work/tmp/chk3_sheet.jpg',quality=82)
