import sys
from PIL import Image
a=Image.open(sys.argv[1]).crop((340,370,680,480)).resize((1360,440),Image.LANCZOS)
b=Image.open(sys.argv[2]).crop((480,240,640,330)).resize((960,540),Image.LANCZOS)
c=Image.new("RGB",(1360,1000),(0,0,0))
c.paste(a,(0,0)); c.paste(b,(0,450))
c.save(sys.argv[3],quality=92)
