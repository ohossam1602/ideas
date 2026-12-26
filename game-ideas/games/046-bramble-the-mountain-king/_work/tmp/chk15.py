import sys,re; sys.path.insert(0,r"D:/Omar Games/games/046-bramble-the-mountain-king/_work/tmp")
from chk_g import *
t=by["N29"]["text"]; i=t.find("Huldre"); print("N29:",t[max(0,i-1200):i+900].replace("\n"," "))
t=by["P312"]["text"]; print("P312:",t[:900].replace("\n"," "))
