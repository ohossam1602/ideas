import glob,os
from PIL import Image
base=r'D:\Omar Games\games\027-pets-hotel\images'
def img(n): return Image.open(glob.glob(os.path.join(base,'%03d-*'%n))[0]).convert('RGB')
def near(n,hexs,tol=28):
    im=img(n).resize((960,540))
    px=list(im.getdata())
    out=[]
    for h in hexs:
        r,g,b=int(h[0:2],16),int(h[2:4],16),int(h[4:6],16)
        c=sum(1 for p in px if abs(p[0]-r)<=tol and abs(p[1]-g)<=tol and abs(p[2]-b)<=tol)
        out.append((h,round(100*c/len(px),2)))
    print(n,out)
def top(n,k=6):
    q=img(n).resize((480,270)).quantize(colors=k,method=Image.Quantize.MEDIANCUT).convert('RGB')
    from collections import Counter
    c=Counter(q.getdata())
    print(n,'top',[('%02X%02X%02X'%p,round(100*v/(480*270))) for p,v in c.most_common(k)])
for n,h in [(33,['042818','238654']),(6,['00FC00','E4FC00','FC6C00','F00000']),(49,['00FC00','E4FC00','FC6C00','F00000']),
            (20,['1D1813','3E3425','BAA270']),(21,['2E2720','44403C','E7D599']),(15,['383429','EBCD7D','6A632E','7493C1']),
            (30,['C29972','D2B18A','543722']),(65,['F9D592','28231E','E1C18A']),(49,['3D2751','495562'])]:
    near(n,h); top(n)
