import glob,os,sys
from PIL import Image,ImageDraw,ImageFont
base='../../../images/'
nums=[int(x) for x in sys.argv[2].split(',')]
tiles=[]
for n in nums:
    f=glob.glob(base+f'{n:03d}-*.jpg')[0]
    im=Image.open(f).convert('RGB'); W,H=im.size
    crop=im.crop((int(W*0.64),0,W,int(H*0.13)))
    crop=crop.resize((520,int(crop.height*520/crop.width)))
    t=Image.new('RGB',(520,crop.height+18),(0,0,0)); t.paste(crop,(0,18))
    ImageDraw.Draw(t).text((4,3),os.path.basename(f),fill=(255,255,0))
    tiles.append(t)
h=max(t.height for t in tiles); cols=3; rows=(len(tiles)+cols-1)//cols
S=Image.new('RGB',(520*cols,h*rows),(40,40,40))
for i,t in enumerate(tiles): S.paste(t,(520*(i%cols),h*(i//cols)))
S.save(sys.argv[1],quality=85); print(sys.argv[1],S.size)
