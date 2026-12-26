import sys, os
from PIL import Image
folder=sys.argv[1]
pts=[('004','skin groundskeeper',1175,412),('004','overalls',1300,650),('004','shirt',1230,570),('004','gloves',1155,612),('004','boots',1225,820),('004','cap',1160,340),('004','paving stone',900,500),('004','cool box',1430,450),('004','watering can',365,630),('004','soil',250,960),('004','tulip',140,898),('004','water tank',450,250),('004','shed wood',1500,150),('004','goose',700,730),('004','grass',900,900),
('009','monument',950,200),('009','path',800,980),('009','hedge leaves',1450,60),('009','bubble',1340,310),
('012','road',1100,560),('012','puddle',700,1000),('012','brick',420,470),('012','brick light',430,610),('012','kerb',600,800),('012','boy jumper blue',1550,500),('012','boy stripe red',1560,442),('012','boy hair',1540,295),('012','boy skin',1470,600),('012','laces',1545,725),('012','door green',760,400),('012','phone box',1640,20)]
for n,label,x,y in pts:
    f=[z for z in os.listdir(folder) if z.startswith(n)][0]
    im=Image.open(os.path.join(folder,f)).convert('RGB')
    box=im.crop((x-3,y-3,x+4,y+4))
    px=[box.getpixel((i,j)) for i in range(7) for j in range(7)]
    r=sum(p[0] for p in px)//49; g=sum(p[1] for p in px)//49; b=sum(p[2] for p in px)//49
    print('%s %-20s #%02X%02X%02X'%(n,label,r,g,b))
