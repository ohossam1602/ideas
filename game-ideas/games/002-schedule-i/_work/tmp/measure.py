import sys
from PIL import Image
sys.stdout.reconfigure(encoding='utf-8')
im=Image.open('D:/Omar Games/games/002-schedule-i/images/031-lab-worker-in-yellow-suit.jpg').convert('RGB')
W,H=im.size
px=im.load()
rows=[]
for y in range(0,H,4):
    xs=[x for x in range(0,W,2) if sum(px[x,y])>60]
    if xs: rows.append((y,min(xs),max(xs),len(xs)*2))
top,bot=rows[0][0],rows[-1][0]
print('size',W,H,'top',top,'bottom',bot,'height',bot-top)
for y,a,b,n in rows[::8]: print(y, round((y-top)/(bot-top),3), 'from',a,'to',b,'width',b-a,'filled',n)
