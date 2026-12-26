from PIL import Image,ImageEnhance
im=Image.open("D:/Omar Games/games/054-granny/_work/view/013-crouching-behind-door-granny-on-stairs.jpg").convert("RGB")
w,h=im.size
c=im.crop((600,150,880,470)).resize((560,640),Image.LANCZOS)
ImageEnhance.Brightness(c).enhance(1.6).save("D:/Omar Games/games/054-granny/_work/tmp/chk054_crop2.jpg",quality=90)
