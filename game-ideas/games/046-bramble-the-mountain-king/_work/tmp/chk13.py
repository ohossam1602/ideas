import sys,re; sys.path.insert(0,r"D:/Omar Games/games/046-bramble-the-mountain-king/_work/tmp")
from chk_g import *
for i,p in [("N355",r"Skogs|guilt|regret|remorse|kill|murder"),("N86",r"Skogs|culpa|arrepent|remord|mat[aó]")]:
    t=by[i]["text"]
    hits=[m.start() for m in re.finditer(p,t,re.I)]
    print("---",i," … ".join(t[max(0,h-200):h+200].replace("\n"," ") for h in hits[:4]))
