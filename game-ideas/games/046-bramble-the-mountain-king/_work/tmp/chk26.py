import sys,re; sys.path.insert(0,r"D:/Omar Games/games/046-bramble-the-mountain-king/_work/tmp")
from chk_g import *
for i,p in [("P64",r"swed|narrat"),("P662",r"swed|narrat"),("P408",r"snap|scream|trap"),("P327",r"silence|quiet"),("P726",r"silence|quiet|тиш"),("P394",r"sound|audio|звук"),("P317",r"folk|fiddle"),("P349",r"crunch"),("N378",r"crying"),("N204",r"crying|tantrum"),("N376",r"once|final|grieg"),("N258",r"hear|sound|raft|головн|sound"),("P57",r"music|tune|song"),("P336",r"sound|talk|voice|dialog"),("P370",r"sound|talk|voice|dialog"),("P193",r"headphone|headset|耳机"),("P825",r"headphone|headset|耳机")]:
    if i not in by: print(i,"missing"); continue
    t=by[i]["text"]; m=re.search(p,t,re.I); s=m.start() if m else 0
    print("---",i, "" if m else "(no match)", t[max(0,s-110):s+170].replace("\n"," "))
