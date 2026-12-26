import sys,re; sys.path.insert(0,r"D:/Omar Games/games/046-bramble-the-mountain-king/_work/tmp")
from chk_g import *
for i in ["P60","N28","N39","N42","P299","P1000","N357","N2"]:
    t=by[i]["text"]
    hits=[m.start() for m in re.finditer(r"\$|€|dollar|euro|price|\bpr[ée]cio|цен|руб|preis|价|價|won|원",t,re.I)]
    print("---",i,by[i]["language"]," … ".join(t[max(0,h-90):h+90].replace("\n"," ") for h in hits[:3]))
