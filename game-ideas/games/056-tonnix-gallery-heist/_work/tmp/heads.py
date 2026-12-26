from PIL import Image, ImageDraw
I='../images/'
items=[('c039 guards',  'cand/c039.jpg',(940,140,1340,420)),
 ('c039 guards2','cand/c039.jpg',(1180,230,1300,360)),
 ('018 guards',  I+'018-winners-two-guards-dancing.jpg',None),
 ('011 portraits', I+'011-guard-view-arrests-left.jpg','TL'),
 ('014 portraits', I+'014-security-room-with-cell.jpg','TL'),
 ('026 portraits', I+'026-corridor-to-exit-and-security.jpg','TL'),
]
W=640; cells=[]
for lab,p,box in items:
    im=Image.open(p).convert('RGB'); w,h=im.size
    if box=='TL': box=(0,0,int(w*0.16),int(h*0.14))
    if box: im=im.crop(box)
    r=min(W/im.width,400/im.height); im=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
    c=Image.new('RGB',(W,420),'white'); c.paste(im,(0,18)); ImageDraw.Draw(c).text((4,3),lab+' '+str((w,h)),fill='black'); cells.append(c)
s=Image.new('RGB',(W*3+8,840+4),'gray')
for k,c in enumerate(cells): s.paste(c,((k%3)*(W+4),(k//3)*424))
s.save('tmp/heads.jpg',quality=82); print(s.size)
