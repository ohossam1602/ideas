from PIL import Image, ImageDraw
import glob, os
names = ['016','019','022','029','032','038','039','050','056','060','061','048']
tiles=[]
for n in names:
    f = glob.glob('images/'+n+'-*.jpg')[0]
    im = Image.open(f).convert('RGB')
    w,h = im.size
    c = im.crop((0,0,int(w*0.30),int(h*0.30)))
    c = c.resize((480, int(480*c.size[1]/c.size[0])))
    d = ImageDraw.Draw(c); d.rectangle((0,c.size[1]-16,60,c.size[1]), fill=(0,0,0)); d.text((4,c.size[1]-13), n, fill=(255,255,0))
    tiles.append(c)
H = max(t.size[1] for t in tiles)
sheet = Image.new('RGB', (480*3, H*4), (0,0,0))
for i,t in enumerate(tiles):
    sheet.paste(t, (480*(i%3), H*(i//3)))
sheet.save('_work/tmp/tasks.jpg', quality=85)
print(sheet.size)
