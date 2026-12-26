import sys,re; sys.path.insert(0,r"D:/Omar Games/games/046-bramble-the-mountain-king/_work/tmp")
from chk_g import *
for i in ["P477","P603","P158","P373","N34","N124"]:
    t=by[i]["text"]; m=re.search(r"moose|hands|hedgehog|Lemus|narrat",t,re.I); s=m.start() if m else 0
    print("---",i,by[i]["kind"],t[max(0,s-200):s+200].replace("\n"," "))
