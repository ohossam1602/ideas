from PIL import Image
from collections import Counter
im=Image.open(r"D:\Omar Games\games\059-goat-simulator\images\015-party-crasher-at-dusk.jpg").convert("RGB")
W,H=im.size
def dom(box,cond):
    px=[p for p in im.crop(box).getdata() if cond(p)]
    if not px: return None
    px.sort(key=lambda p:sum(p))
    n=len(px); core=px[int(n*0.5):int(n*0.95)] or px
    r=sum(p[0] for p in core)//len(core); g=sum(p[1] for p in core)//len(core); b=sum(p[2] for p in core)//len(core)
    return "#%02X%02X%02X"%(r,g,b), n
s=W/1280
def B(a,b,c,d): return (int(a*s),int(b*s),int(c*s),int(d*s))
print("score word", dom(B(27,28,103,56), lambda p:p[1]>150 and p[1]>p[0]))
print("combo pts", dom(B(568,598,662,634), lambda p:p[0]>130 and p[1]>90 and p[2]<130))
print("multiplier", dom(B(665,598,715,634), lambda p:p[2]>150 and p[0]<130))
print("trick name", dom(B(570,660,705,690), lambda p:p[1]>150 and p[0]<170 and p[2]<150))
print("magenta", dom(B(440,155,840,212), lambda p:p[0]>130 and p[2]>130 and p[1]<80))
