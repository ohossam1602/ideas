import sys
from PIL import Image, ImageDraw
def fit(p,w,h,box=None):
    im=Image.open(p).convert('RGB')
    if box: im=im.crop(box)
    r=min(w/im.width,h/im.height); im=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS); return im
def sheet(items,cols,w,h,out):
    rows=(len(items)+cols-1)//cols
    s=Image.new('RGB',(cols*(w+6),rows*(h+20)),'white'); d=ImageDraw.Draw(s)
    for i,(p,lab,box) in enumerate(items):
        im=fit(p,w,h,box); x=(i%cols)*(w+6); y=(i//cols)*(h+20); d.text((x+2,y+3),lab,fill='black'); s.paste(im,(x,y+18))
    s.save(out,quality=80); print(out,s.size)
V='view/'
sheet([(f'cand/c0{n}.jpg',f'c0{n}',None) for n in range(32,41)],3,640,380,'tmp/players.jpg')
I='../images/'
sheet([(I+'018-winners-two-guards-dancing.jpg','018',None),(I+'010-entrance-reception-security-door.jpg','010',None),(I+'011-guard-view-arrests-left.jpg','011',None),(I+'014-security-room-with-cell.jpg','014',None),(I+'015-theft-in-the-photo-gallery.jpg','015',None),(I+'026-corridor-to-exit-and-security.jpg','026',None)],3,640,380,'tmp/guards.jpg')
