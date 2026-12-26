import sys,os
from PIL import Image
d,o=sys.argv[1],sys.argv[2]
ims=[]
for n in sys.argv[3:]:
    f=[x for x in os.listdir(d) if x.startswith(n)][0]
    im=Image.open(os.path.join(d,f)).convert("RGB"); im=im.resize((960,int(im.size[1]*960/im.size[0]))); ims.append(im)
h=max(i.size[1] for i in ims)
W=Image.new("RGB",(1920,h*((len(ims)+1)//2)))
for k,i in enumerate(ims): W.paste(i,((k%2)*960,(k//2)*h))
W.save(o,quality=88); print(W.size)
