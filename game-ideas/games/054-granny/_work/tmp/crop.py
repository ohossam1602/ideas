from PIL import Image
im = Image.open(r'D:/Omar Games/games/054-granny/images/117-players-own-store-in-a-corner.jpg').convert('RGB')
w, h = im.size
box = (int(w*0.23), int(h*0.14), int(w*0.52), int(h*0.50))
im.crop(box).resize((740, int(740*(box[3]-box[1])/(box[2]-box[0])))).save(r'D:/Omar Games/games/054-granny/_work/tmp/crop117.jpg', quality=85)
def mean(path):
    a = Image.open(path).convert('L')
    W, H = a.size
    c = a.crop((int(W*0.2), int(H*0.2), int(W*0.8), int(H*0.8)))
    px = list(c.getdata())
    return 100.0*sum(px)/len(px)/255.0
import glob, os
for n in ['007','008','011','014','015','016','026','030','031','032','033','034','035','037','062','100','114','115','117','119','125','127']:
    f = glob.glob(r'D:/Omar Games/games/054-granny/images/' + n + '-*.jpg')
    if f: print(n, round(mean(f[0]),1), os.path.basename(f[0]))
