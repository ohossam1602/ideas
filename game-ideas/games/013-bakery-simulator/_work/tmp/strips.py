import glob,os,sys
from PIL import Image, ImageDraw
base='D:/Omar Games/games/013-bakery-simulator/'
skip=('005','006','007','008','099','c128','c131','c144','c147','033','062')
names="c050 c071 c072 c073 c074 c083 013 014 015 016 017 019 020 025 026 027 028 029 031 032 034 035 036 037 038 039 040 041 042 043 044 045 046 048 056 058 063 087 088".split()
def find(n):
    g=glob.glob(base+'_work/cand/'+n+'.jpg') if n.startswith('c') else glob.glob(base+'images/'+n+'-*.jpg')
    return g[0] if g else None
tiles=[]
for n in names:
    p=find(n)
    if not p: continue
    im=Image.open(p).convert('RGB'); W,H=im.size
    c=im.crop((int(W*0.80),int(H*0.14),W,int(H*0.46)))
    w=260; h=round(c.height*w/c.width); tiles.append((n,c.resize((w,h),Image.LANCZOS)))
cols=6; th=max(t.height for _,t in tiles)
out=Image.new('RGB',(cols*262,((len(tiles)+cols-1)//cols)*(th+4)),(30,30,30)); d=ImageDraw.Draw(out)
for i,(n,t) in enumerate(tiles):
    x=(i%cols)*262; y=(i//cols)*(th+4); out.paste(t,(x,y)); d.rectangle((x,y,x+34,y+12),fill=(0,0,0)); d.text((x+2,y+1),n,fill=(255,255,0))
out.save(base+'_work/tmp/titles.jpg',quality=82); print(out.size, len(tiles))
