import sys,re; sys.path.insert(0,r"D:/Omar Games/games/046-bramble-the-mountain-king/_work/tmp")
from chk_g import *
for i,p in [("P501",r"better|little night"),("P104",r"little night|folklore"),("P290",r"little night"),("N79",r"Brothers|Unravel"),("N36",r"Brothers|better"),("N60",r"Plague|Kena"),("P169",r"Apsulov|frighten"),("N67",r"little night"),("N408",r"little night|inside"),("P372",r"."),("N372",r"pregnan|baby"),("P689",r"book|worm")]:
    if i not in by: print(i,"missing"); continue
    t=by[i]["text"]; m=re.search(p,t,re.I); s=m.start() if m else 0
    print("---",i,by[i]["kind"],by[i]["language"], t[max(0,s-150):s+220].replace("\n"," "))
