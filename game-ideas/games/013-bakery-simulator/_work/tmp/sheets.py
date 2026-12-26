from PIL import Image, ImageDraw
import glob
base='D:/Omar Games/games/013-bakery-simulator/'
nums=['057','059','068','069','070','071','074','076','079','080','081','082','083','084','085','087','088','089','090','091','092','093','094','095','096','097','098','099','100']
W,H=640,360
for s in range(0,len(nums),6):
    part=nums[s:s+6]
    out=Image.new('RGB',(W*2,(H+16)*3),'black'); d=ImageDraw.Draw(out)
    for i,n in enumerate(part):
        p=glob.glob(base+'images/'+n+'-*.jpg')[0]; im=Image.open(p).convert('RGB'); ow,oh=im.size
        im.thumbnail((W,H),Image.LANCZOS)
        x=(i%2)*W; y=(i//2)*(H+16)
        d.text((x+4,y+2),'%s  %dx%d'%(p.split('\\')[-1].split('/')[-1][:-4],ow,oh),fill=(255,255,0))
        out.paste(im,(x,y+16))
    out.save(base+'_work/tmp/sheet%d.jpg'%(s//6+1),quality=80)
print('ok')
