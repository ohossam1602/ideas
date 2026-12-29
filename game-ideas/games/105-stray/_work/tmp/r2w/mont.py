from PIL import Image,ImageDraw
import glob,sys
groups={'a':['022','054','025','006','012','049'],'b':['001','041','045','050','033','055'],'c':['051','037','007','052','029','056'],'d':['010','038','013','035','036','015']}
for g,l in groups.items():
    im=Image.new('RGB',(1560,1000))
    for i,n in enumerate(l):
        p=Image.open(glob.glob(f'view/{n}-*')[0]).convert('RGB'); p.thumbnail((776,330))
        x,y=(i%2)*780,(i//2)*333; im.paste(p,(x,y)); ImageDraw.Draw(im).text((x+4,y+4),n,fill='yellow')
    im.save(f'tmp/r2w/{g}.jpg',quality=85)
