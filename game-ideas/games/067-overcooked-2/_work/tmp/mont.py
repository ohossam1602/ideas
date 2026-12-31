from PIL import Image
import sys
b='/home/user/gmwork/games/067-overcooked-2/_work/cand/'
im=Image.new('RGB',(1600,1810))
for i,c in enumerate(['c054','c056','c058','c061','c067','c069','c071','c082']):
    p=Image.open(b+c+'.jpg').convert('RGB'); p.thumbnail((800,450))
    im.paste(p,((i%2)*800,(i//2)*452))
im.save('mont-a.jpg',quality=82)
i='/home/user/gmwork/games/067-overcooked-2/images/'
a=Image.open(i+'036-bug-giant-steak-in-the-wizard-kitchen.jpg').convert('RGB'); print(a.size)
s=a.size[0]/1280
def crop(im,b): return im.crop([int(x*s) for x in b])
crop(a,(500,180,1050,640)).save('crop-036.jpg',quality=85)
a=Image.open(i+'024-swamp-rafts-with-belts-and-fire.jpg').convert('RGB'); s=a.size[0]/1280; print(a.size)
crop(a,(300,100,850,680)).save('crop-024.jpg',quality=85)
