from PIL import Image, ImageDraw
B="D:/Omar Games/games/040-little-nightmares-ii/"
import glob
def g(n): return Image.open(glob.glob(B+'images/'+n+'-*')[0]).convert('RGB')
def c(n): return Image.open(B+'_work/cand/'+n+'.jpg').convert('RGB')
parts=[]
a=g('029'); parts.append(('029 right part',a.crop((250,200,966,596))))
a=g('052'); parts.append(('052 window',a.crop((150,500,750,1080))))
a=g('091'); parts.append(('091 floor',a.crop((500,350,1182,794))))
a=g('070'); parts.append(('070 left',a.crop((100,430,800,813))))
a=c('c194'); parts.append(('c194 street',a.crop((250,250,560,405)).resize((930,465))))
a=c('c197'); parts.append(('c197',a))
a=c('c190'); parts.append(('c190',a.crop((120,220,560,405)).resize((880,370))))
a=c('c181'); parts.append(('c181',a))
W=760
s=Image.new('RGB',(2*W,4*440)); d=ImageDraw.Draw(s)
for i,(t,p) in enumerate(parts):
    p.thumbnail((W-6,418)); x=(i%2)*W; y=(i//2)*440
    s.paste(p,(x,y+18)); d.text((x+3,y+3),t,fill=(255,255,0))
s.save('crops.jpg',quality=80); print(s.size)
