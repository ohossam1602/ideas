from PIL import Image
B="D:/Omar Games/games/007-fast-food-simulator/images/"
def avg(f,box):
    im=Image.open(B+f).convert("RGB"); W,H=im.size
    x0,y0,x1,y1=box
    c=im.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H))).resize((1,1),Image.BOX).getpixel((0,0))
    return "#%02X%02X%02X"%c
k="011-kitchen-official-view.jpg"
print("tile wall", avg(k,(0.18,0.08,0.30,0.18)))
print("floor", avg(k,(0.84,0.60,0.93,0.75)))
print("steel table", avg(k,(0.17,0.75,0.25,0.85)))
print("ketchup", avg(k,(0.17,0.78,0.21,0.85)))
print("mayo", avg(k,(0.235,0.72,0.255,0.80)))
print("mustard", avg(k,(0.27,0.75,0.29,0.82)))
print("cheese", avg(k,(0.385,0.68,0.41,0.70)))
print("lettuce", avg(k,(0.445,0.555,0.47,0.57)))
print("monitor bar", avg(k,(0.40,0.125,0.48,0.135)))
f="001-restaurant-front-day.jpg"
print("sky", avg(f,(0.40,0.05,0.60,0.15)))
print("awning", avg(f,(0.36,0.56,0.39,0.60)))
print("brick", avg(f,(0.36,0.43,0.48,0.47)))
c="005-front-counter-full-service.jpg"
im=Image.open(B+c); print(im.size)
print("yellow ceiling", avg(c,(0.70,0.01,0.80,0.03)))
