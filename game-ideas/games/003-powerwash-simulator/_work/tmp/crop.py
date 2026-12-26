from PIL import Image
import glob
base='D:/Omar Games/games/003-powerwash-simulator/images/'
def get(n):
    return Image.open(glob.glob(base+n+'-*.jpg')[0]).convert('RGB')
a=get('031'); a=a.crop((120,60,280,190)).resize((800,650),Image.LANCZOS)
b=get('059'); b=b.resize((800,518),Image.LANCZOS)
c=get('077'); c=c.crop((0,0,1300,620)).resize((800,382),Image.LANCZOS)
d=get('075'); d=d.crop((700,300,1900,900)).resize((800,400),Image.LANCZOS)
W=Image.new('RGB',(1610,1180),(0,0,0))
W.paste(a,(0,0)); W.paste(b,(805,0)); W.paste(c,(0,660)); W.paste(d,(805,660))
W.save('D:/Omar Games/games/003-powerwash-simulator/_work/tmp/crop1.jpg',quality=80)
