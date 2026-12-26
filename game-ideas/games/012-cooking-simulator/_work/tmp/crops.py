from PIL import Image,ImageDraw
import glob
def v(n): return Image.open(glob.glob('_work/view/%s-*.jpg'%n)[0]).convert('RGB')
boxes=[('005',(430,120,980,400)),('014',(880,310,1150,450)),('015',(120,60,1140,420)),('025',(360,220,900,520)),('029',(350,520,800,720)),('038',(240,0,1280,320))]
def sheet(boxes,name):
    W,H=640,360
    s=Image.new('RGB',(1282,((len(boxes)+1)//2)*362),(255,0,255))
    for i,(n,b) in enumerate(boxes):
        c=v(n).crop(b); r=min(W/c.width,H/c.height); c=c.resize((int(c.width*r),int(c.height*r)),Image.LANCZOS)
        cell=Image.new('RGB',(W,H),(0,0,0)); cell.paste(c,((W-c.width)//2,(H-c.height)//2))
        d=ImageDraw.Draw(cell); d.rectangle([0,0,46,18],fill=(255,255,0)); d.text((4,3),n,fill=(0,0,0))
        s.paste(cell,((i%2)*642,(i//2)*362))
    s.save('_work/tmp/'+name,quality=90)
pass

sheet([('014',(930,355,1130,425)),('038',(970,0,1140,190)),('052',(440,200,830,500)),('053',(280,360,1000,720)),('055',(450,200,800,420)),('060',(960,590,1210,720))],'z2.jpg')
