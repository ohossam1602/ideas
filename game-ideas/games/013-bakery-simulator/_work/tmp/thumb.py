from PIL import Image, ImageDraw
base='D:/Omar Games/games/013-bakery-simulator/_work/'
ids=['c148','c149','c150','c151','c152','c153']
tiles=[]
for i in ids:
    im=Image.open(base+f'cand/{i}.jpg').convert('RGB'); print(i,im.size)
    im.thumbnail((380,620)); tiles.append((i,im))
W=380*3+20; out=Image.new('RGB',(W,1260),(40,40,40)); d=ImageDraw.Draw(out)
for n,(i,im) in enumerate(tiles):
    x=(n%3)*390; y=(n//3)*630
    out.paste(im,(x,y)); d.text((x+3,y+3),i,fill=(255,255,0))
out.save(base+'tmp/thumbs148.jpg',quality=70); print(out.size)
