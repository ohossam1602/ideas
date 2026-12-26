import sys
from PIL import Image
base=r"D:/Omar Games/games/055-neighbours-from-hell/_work/"
jobs=[("cand/c135.jpg",(600,480,800,600),4),("../images/106-potters-wheel-with-engine.jpg",(600,480,800,600),4),
("../images/018-cellar-electric-shock.jpg",(960,768,1280,960),3),("../images/017-bedroom-rage.jpg",(960,768,1280,960),3),
("../images/021-study-electric-shock-2003.jpg",(600,480,800,600),4),("../images/019-tangled-in-the-rubber-cord.jpg",(600,480,800,600),4)]
W=[]
for f,box,s in jobs:
    im=Image.open(base+f).convert("RGB").crop(box)
    im=im.resize((640,int(640*im.size[1]/im.size[0])))
    W.append(im)
h=max(i.size[1] for i in W)
out=Image.new("RGB",(640*3,h*2))
for k,i in enumerate(W):
    out.paste(i,((k%3)*640,(k//3)*h))
out.save(base+"tmp/counters.jpg",quality=80)
print(out.size)
