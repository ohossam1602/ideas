import sys, os
from PIL import Image
folder=sys.argv[1]
pts=[('034','goose body',850,770),('034','goose underside',850,803),('034','beak',692,736),('034','foot',802,846),('034','soap pink',670,755),('034','bath tub',760,190),('034','cardigan purple',1385,360),('034','cap raspberry',1240,205),('034','apron grey-green',1300,560),('034','boot navy',1360,660),('034','edge brick',1440,60),('034','bubble white',1190,70),('034','skin light',1275,280),('034','grass',900,950),('034','grass shadow',820,890),
('017','phone box red',527,660),('017','TV shop blue',970,250),
('013','pillar box red',1720,700),('013','road',1200,250),
('008','cool box orange',300,470),('008','boot brown',500,450),('008','sun hat',640,60),
('003','yellow crate',705,215),('003','hose orange',350,400),('003','overalls green',868,265),('003','shirt blue',905,215),('003','cap brown',868,132),
('056','bell gold',775,120),('056','bell pile',682,508),('039','rose red',648,480),
('054','grocer yellow',1090,560),('004','skin brown',640,300)]
for n,label,x,y in pts:
    f=[z for z in os.listdir(folder) if z.startswith(n)][0]
    im=Image.open(os.path.join(folder,f)).convert('RGB')
    x=min(x,im.width-4); y=min(y,im.height-4)
    box=im.crop((x-3,y-3,x+4,y+4))
    d=list(box.getdata()); r=sum(p[0] for p in d)//len(d); g=sum(p[1] for p in d)//len(d); b=sum(p[2] for p in d)//len(d)
    print('%s %-18s (%d,%d of %dx%d) #%02X%02X%02X'%(n,label,x,y,im.width,im.height,r,g,b))
