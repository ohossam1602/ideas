import sys,glob
from PIL import Image
for n in sys.argv[1:]:
    f=glob.glob(f'/home/claude/run/game-ideas/games/090-the-long-dark/images/{n}-*.jpg')[0]
    im=Image.open(f).convert('RGB')
    w,h=im.size
    # cut signs/black bars roughly
    im=im.crop((int(w*.03),int(h*.12),int(w*.97),int(h*.85))).resize((160,90))
    q=im.quantize(6,method=Image.MEDIANCUT,kmeans=5)
    p=q.getpalette(); c=sorted(q.getcolors(),reverse=True)
    print(n,f.split('/')[-1][4:-4],' '.join('#%02x%02x%02x %d%%'%(p[i*3],p[i*3+1],p[i*3+2],round(k/144)) for k,i in c))
