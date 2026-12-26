from PIL import Image
base="D:/Omar Games/games/060-squirrel-with-a-gun/"
def cut(src,box,out,target=640):
    im=Image.open(base+src)
    f=im.width/1280.0
    c=im.crop(tuple(int(v*f) for v in box))
    s=max(1.0,target/max(c.size))
    c=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS)
    c.save(base+out,quality=90)
    print(src,im.size,c.size)
cut("images/068-yee-haw-saloon.jpg",(895,390,1070,470),"_work/tmp/c068-bottles.jpg")
cut("images/096-photo-mode-controls-at-the-pool.jpg",(540,490,650,540),"_work/tmp/c096-gun.jpg",440)
cut("images/105-tough-streets-reload-wheels.jpg",(690,430,790,540),"_work/tmp/c105-wheels.jpg",440)
cut("images/105-tough-streets-reload-wheels.jpg",(430,0,500,60),"_work/tmp/c105-flag.jpg",280)
