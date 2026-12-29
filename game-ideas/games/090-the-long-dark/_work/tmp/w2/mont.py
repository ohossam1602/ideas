import sys
from PIL import Image, ImageDraw
out=sys.argv[1]; ids=sys.argv[2:]
W,H=900,506
im=Image.new('RGB',(W*2,(H+18)*((len(ids)+1)//2)))
d=ImageDraw.Draw(im)
for i,c in enumerate(ids):
    p=Image.open(f'/home/claude/run/game-ideas/games/090-the-long-dark/_work/cand/{c}.jpg').convert('RGB')
    p.thumbnail((W,H)); x=(i%2)*W; y=(i//2)*(H+18)
    d.text((x+4,y+3),c,fill='yellow'); im.paste(p,(x,y+18))
im.save(f'/home/claude/run/game-ideas/games/090-the-long-dark/_work/tmp/w2/{out}.jpg',quality=80)
