from PIL import Image, ImageDraw
import pathlib
B=pathlib.Path("/home/user/gmwork/games/036-amnesia-the-dark-descent/_work")
fs=sorted((B/"cand").glob("c*.jpg"))
print(len(fs))
W,H,C=300,190,6
n=36
for k in range(0,len(fs),n):
    part=fs[k:k+n]; rows=(len(part)+C-1)//C
    im=Image.new("RGB",(W*C,(H+14)*rows),"white"); d=ImageDraw.Draw(im)
    for i,f in enumerate(part):
        t=Image.open(f).convert("RGB"); t.thumbnail((W-4,H-2))
        x,y=(i%C)*W,(i//C)*(H+14); im.paste(t,(x+2,y+12)); d.text((x+3,y),f.stem,fill="red")
    im.save(B/"tmp"/f"left{k//n}.jpg",quality=75)
t=Image.open(B.parent/"images/028-servant-with-body-at-the-well.jpg"); t.thumbnail((1100,700)); t.convert("RGB").save(B/"tmp/v028.jpg",quality=80)
