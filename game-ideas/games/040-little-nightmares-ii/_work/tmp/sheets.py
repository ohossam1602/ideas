from PIL import Image,ImageDraw
import glob,os
fs=sorted(glob.glob('../../images/*.jpg'))
W,H=400,250; C=4
for k in range(5):
    sel=fs[k*20:(k+1)*20]
    sheet=Image.new('RGB',(W*C,H*5),(0,0,0)); d=ImageDraw.Draw(sheet)
    for i,f in enumerate(sel):
        im=Image.open(f).convert('RGB'); w0,h0=im.size; im.thumbnail((W,H-18))
        x,y=(i%C)*W,(i//C)*H
        sheet.paste(im,(x+(W-im.width)//2,y+18+(H-18-im.height)//2))
        d.text((x+3,y+3),os.path.basename(f)[:48]+' '+str(w0)+'x'+str(h0),fill=(255,255,0))
    sheet.save('all-%d.jpg'%(k+1),quality=82)
