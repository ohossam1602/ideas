# usage: sheet4.py OUT n1 n2 n3 n4 ... : 2x2 light contact sheets of kept pictures (own small copies)
import sys,glob
from PIL import Image,ImageDraw
sys.stdout.reconfigure(encoding='utf-8')
base='D:/Omar Games/games/002-schedule-i/'
out=sys.argv[1]; ns=sys.argv[2:]
W,H=800,450
for k in range(0,len(ns),4):
    g=ns[k:k+4]
    S=Image.new('RGB',(W*2,H*2),(40,40,40)); d=ImageDraw.Draw(S)
    for i,n in enumerate(g):
        p=glob.glob(base+'images/'+n+'-*')[0]
        im=Image.open(p).convert('RGB'); im.thumbnail((W,H))
        x=(i%2)*W+(W-im.width)//2; y=(i//2)*H+(H-im.height)//2
        S.paste(im,(x,y)); d.rectangle((x,y,x+44,y+18),fill=(0,0,0)); d.text((x+6,y+3),n,fill=(255,255,0))
    f=base+'_work/view/%s-%d.jpg'%(out,k//4+1)
    S.save(f,quality=72); print(f)
