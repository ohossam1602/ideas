# usage: stack.py out file1 file2 ... : puts crops side by side
import sys
from PIL import Image
out=sys.argv[1]; ims=[Image.open(f).convert('RGB') for f in sys.argv[2:]]
h=max(i.height for i in ims); w=sum(i.width for i in ims)+10*(len(ims)-1)
c=Image.new('RGB',(w,h),(60,60,60)); x=0
for i in ims: c.paste(i,(x,0)); x+=i.width+10
c.save(out,quality=80); print(c.size)
