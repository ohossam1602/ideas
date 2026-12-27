from PIL import Image
import glob
b='/home/user/gmwork/games/098-superliminal/_work/view/'
t='/home/user/gmwork/games/098-superliminal/_work/tmp/'
def sheet(ids,out):
    ims=[Image.open(glob.glob(b+i+'-*.jpg')[0]).convert('RGB') for i in ids]
    W=760; ims=[i.resize((W,int(i.height*W/i.width))) for i in ims]
    rows=[ims[k:k+2] for k in range(0,len(ims),2)]
    s=Image.new('RGB',(W*2+6,sum(max(i.height for i in r)+6 for r in rows))); y=0
    for r in rows:
        x=0
        for i in r: s.paste(i,(x,y)); x+=W+6
        y+=max(i.height for i in r)+6
    s.save(t+out,quality=80); print(out,s.size)
sheet(['002','010','012','016','036','040'],'chk1_a.jpg'); sheet(['041','043','044','046','047','053'],'chk1_b.jpg'); sheet(['055','056','057','059'],'chk1_c.jpg')
