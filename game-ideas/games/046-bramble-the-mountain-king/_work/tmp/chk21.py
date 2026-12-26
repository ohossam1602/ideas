import sys,re; sys.path.insert(0,r"D:/Omar Games/games/046-bramble-the-mountain-king/_work/tmp")
from chk_g import *
for i in ["N135","N187","N206"]:
    t=by[i]["text"]; print("---",i,by[i]["language"],t[:700].replace("\n"," "))
