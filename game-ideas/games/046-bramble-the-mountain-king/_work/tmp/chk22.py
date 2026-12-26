import sys,re; sys.path.insert(0,r"D:/Omar Games/games/046-bramble-the-mountain-king/_work/tmp")
from chk_g import *
for i,p in [("P241",r"wasd|key|bind|клавиш"),("N393",r"mouse|key|bind|button|мыш"),("P515",r"checkpoint|save|quit|exit|чекпо"),("P523",r"save|сохран"),("P382",r"gamma|bright|ярк"),("N383",r"gamma|bright|ярк|亮"),("N312",r"stick|run|walk"),("N320",r"jump"),("P838",r"controller|pad|gamepad|手柄|геймпад"),("P1067",r"d-?pad|cross|arrow"),("N365",r"ring|circle|throw"),("P617",r"press|mash|hold|tap")]:
    if i not in by: print(i,"missing"); continue
    t=by[i]["text"]; m=re.search(p,t,re.I); s=m.start() if m else 0
    print("---",i, t[max(0,s-160):s+200].replace("\n"," "))
