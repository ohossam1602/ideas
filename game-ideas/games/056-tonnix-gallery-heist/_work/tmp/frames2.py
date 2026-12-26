import gzip,hashlib,io,sys
from PIL import Image, ImageDraw
C='D:/Omar Games/tools/state/cache/'
U={'arr':'https://clan.fastly.steamstatic.com/images/46784772/da0b5288da7f7497912e58bc480a6b68b9a70a7e.gif',
   'tut':'https://clan.fastly.steamstatic.com/images/46784772/5cb4ced7d8fae82bd391fd16ebb642e04a67eda0.gif',
   'cut':'https://clan.fastly.steamstatic.com/images/46784772/480f85f91337b3a1d83ff4f47ea1c1c0c30c6a49.gif'}
def load(k):
    p=C+hashlib.sha1(U[k].encode()).hexdigest()+'.gz'
    im=Image.open(io.BytesIO(gzip.decompress(open(p,'rb').read())))
    fr=[]; dur=[]
    for i in range(im.n_frames):
        im.seek(i); fr.append(im.convert('RGB').copy()); dur.append(im.info.get('duration'))
    return fr,dur
def sheet(k,idx,box,out,cols=4,w=400):
    fr,d=load(k); print(k,len(fr),'frames',sum(d)/1000,'s')
    cells=[]
    for i in idx:
        c=fr[i].crop(box); c=c.resize((w,int(c.height*w/c.width)),Image.LANCZOS); dr=ImageDraw.Draw(c); dr.rectangle((0,0,60,14),fill='black'); dr.text((2,1),f'{k} {i}',fill='yellow'); cells.append(c)
    h=cells[0].height; rows=(len(cells)+cols-1)//cols
    s=Image.new('RGB',(cols*(w+4),rows*(h+4)))
    for n,c in enumerate(cells): s.paste(c,((n%cols)*(w+4),(n//cols)*(h+4)))
    s.save(out,quality=78); print(out,s.size)
if __name__=='__main__':
    sheet('arr',range(0,16),(250,180,560,450),'tmp/arr-lift.jpg')
    sheet('tut',range(0,156,6),(0,0,400,130),'tmp/tut-steps.jpg',cols=4,w=400)
