from PIL import Image
import glob,os
i='/home/user/gmwork/games/067-overcooked-2/images/'
c='/home/user/gmwork/games/067-overcooked-2/_work/cand/'
fs=sorted(glob.glob(i+'0*.jpg'))
fs=[f for f in fs if os.path.basename(f)[:3] in '015 018 019 020 021 022 023 024 025 026 027 028 029 030 031 032 033 034 035 036 045 046 049 051 052 053 057 058 060'.split()]+[c+x+'.jpg' for x in 'c032 c058 c061 c067 c069 c071'.split()]
out=Image.new('RGB',(840,30*len(fs)+10)); 
y=0
from PIL import ImageDraw
d=ImageDraw.Draw(out)
for f in fs:
    p=Image.open(f).convert('RGB'); w,h=p.size
    # letterbox: find content
    ar=w/h
    # vertical bars top/bottom: detect black rows
    g=p.convert('L').resize((8,h)); 
    top=0
    while top<h//4 and max(g.crop((0,top,8,top+1)).getdata())<12: top+=1
    bot=h
    while bot>h*3//4 and max(g.crop((0,bot-1,8,bot)).getdata())<12: bot-=1
    ch=bot-top; s=ch/720
    x0=w-int((1280-1035)*s); x1=w-int((1280-1255)*s)
    box=(x0,top+int(622*s),x1,top+int(700*s))
    t=p.crop(box).resize((84,30))
    # measure
    row=top+int(681*s); xs=[]
    for x in range(int(w-(1280-1050)*s),int(w-(1280-1200)*s)):
        r,gg,b=p.getpixel((x,row)); xs.append((r,gg,b))
    n=len(xs); fill=sum(1 for r,gg,b in xs if max(r,gg)-b>40)
    out.paste(p.crop(box).resize((160,57)).resize((84,30)),(0,y)); d.text((100,y+8),os.path.basename(f)[:40]+'  fill %.2f of %d top %d'%(fill/n,n,top),fill='white')
    y+=30
out=out.resize((1680,out.size[1]*2)); out.save('bars.png')
