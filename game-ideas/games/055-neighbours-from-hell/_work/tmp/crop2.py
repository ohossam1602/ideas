from PIL import Image
base="D:/Omar Games/games/055-neighbours-from-hell/images/"
import glob
W=[]
for n in ["009","111","015","020","107","109","108","021"]:
    f=glob.glob(base+n+"-*.jpg")[0]
    im=Image.open(f).convert("RGB"); w,h=im.size
    # 4:3 game picture, control panel at the bottom right quarter
    c=im.crop((int(w*.74),int(h*.79),w,h)).resize((480,int(480*(h*.21)/(w*.26))))
    W.append(c); print(n,im.size)
hh=max(i.size[1] for i in W)
o=Image.new("RGB",(480*4,hh*2))
for k,i in enumerate(W): o.paste(i,((k%4)*480,(k//4)*hh))
o.save("D:/Omar Games/games/055-neighbours-from-hell/_work/tmp/counters2.jpg",quality=82); print(o.size)
