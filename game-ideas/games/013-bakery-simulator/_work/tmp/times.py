from PIL import Image
base='D:/Omar Games/games/013-bakery-simulator/_work/'
out=Image.new('RGB',(900,6*90),'white')
for n,i in enumerate(['c148','c149','c150','c151','c152','c153']):
    im=Image.open(base+f'cand/{i}.jpg').convert('RGB'); W,H=im.size
    h=round(W*9/16); top=(H-h)//2
    im=im.crop((0,top,W,top+h)).resize((1920,1080),Image.LANCZOS)
    c=im.crop((960,170,1600,260)).resize((640,90),Image.LANCZOS)
    out.paste(c,(0,n*90))
out.crop((0,0,640,540)).save(base+'tmp/times.jpg',quality=80)
