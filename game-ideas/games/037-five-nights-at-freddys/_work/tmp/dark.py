import json,sys,os
from PIL import Image
c=json.load(open('cand.json',encoding='utf-8'))
for x in c:
    p=os.path.join('cand',x['id']+'.jpg')
    if x.get('kept') or not os.path.exists(p): continue
    im=Image.open(p).convert('L').resize((160,90))
    h=im.histogram(); n=sum(h)
    black=sum(h[:24])/n; white=sum(h[200:])/n
    if black>0.85 and white>0.003: print(x['id'],round(black,2),round(white,3),x['w'],x['h'],x['page'][-40:])
