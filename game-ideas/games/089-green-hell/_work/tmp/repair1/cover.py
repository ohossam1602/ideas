# covers a player's name in two pictures with a plain dark bar; nothing else is touched
import sys
from PIL import Image, ImageDraw, ImageChops, JpegImagePlugin
root=sys.argv[1]
for n,box in (("055-bananas-on-the-table.jpg",(1024,126,1130,160)),("081-friend-asleep-in-the-hammock.jpg",(656,192,764,226))):
    p=f"{root}/{n}"; im=Image.open(p); q=im.quantization; s=JpegImagePlugin.get_sampling(im)
    old=im.convert("RGB"); new=old.copy(); ImageDraw.Draw(new).rectangle(box,fill=(24,24,24))
    new.save(p,"JPEG",qtables=q,subsampling=s,optimize=True)
    d=ImageChops.difference(old,Image.open(p).convert("RGB")); ImageDraw.Draw(d).rectangle((box[0]-16,box[1]-16,box[2]+16,box[3]+16),fill=(0,0,0))
    print(n,im.size,"largest change outside the bar:",max(e[1] for e in d.getextrema()))
