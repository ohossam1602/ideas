from PIL import Image, ImageDraw, ImageFilter
p="D:/Omar Games/games/058-thief-simulator/images/093-main-menu-with-adverts.jpg"
im=Image.open(p).convert("RGB"); print(im.size)
box=(1815,948,1908,994)
patch=im.crop((1815,900,1908,946)).filter(ImageFilter.GaussianBlur(14))
im.paste(patch,box[:2])
im.save(p,"JPEG",quality=90,optimize=True)
im.crop((1500,780,1920,1080)).save("D:/Omar Games/games/058-thief-simulator/_work/view/check093.jpg","JPEG",quality=80)
