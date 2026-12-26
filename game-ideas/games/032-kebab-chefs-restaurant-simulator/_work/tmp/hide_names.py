# makes players' names and portraits unreadable in three pictures
from PIL import Image, ImageFilter
import os
B=r"D:/Omar Games/games/032-kebab-chefs-restaurant-simulator/images/"
jobs={
 "086-winter-square-with-giant-tree-and-snowman.jpg":[(696,421,768,447)],
 "088-pub-inside-drums-and-dartboard.jpg":[(268,170,382,214),(393,186,515,224),(514,261,564,278),(514,290,564,306),(650,260,694,277),(648,290,694,306)],
 "098-tutorial-father-and-broken-furniture-quest.jpg":[(543,53,766,117)],
}
for n,boxes in jobs.items():
    im=Image.open(B+n).convert("RGB")
    k=im.width/1280
    for b in boxes:
        q=tuple(int(round(v*k)) for v in b)
        part=im.crop(q)
        w,h=part.size
        small=part.resize((max(1,w//40),max(1,h//26)),Image.BOX)
        part=small.resize((w,h),Image.BICUBIC).filter(ImageFilter.GaussianBlur(6))
        im.paste(part,q)
    im.save(B+n,quality=90,optimize=True)
    print(n,im.size,os.path.getsize(B+n))
# one small sheet for looking at the result
parts=[]
for n,box in [("086-winter-square-with-giant-tree-and-snowman.jpg",(640,380,840,480)),("088-pub-inside-drums-and-dartboard.jpg",(250,150,710,330)),("098-tutorial-father-and-broken-furniture-quest.jpg",(500,20,800,140))]:
    im=Image.open(B+n); k=im.width/1280
    parts.append(im.crop(tuple(int(v*k) for v in box)))
W=max(p.width for p in parts); H=sum(p.height for p in parts)
s=Image.new("RGB",(W,H),"black"); y=0
for p in parts: s.paste(p,(0,y)); y+=p.height
s.save(r"D:/Omar Games/games/032-kebab-chefs-restaurant-simulator/_work/tmp/names.jpg",quality=80)
print(s.size)
