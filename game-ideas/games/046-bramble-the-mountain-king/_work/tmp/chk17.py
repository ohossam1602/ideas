import sys,re; sys.path.insert(0,r"D:/Omar Games/games/046-bramble-the-mountain-king/_work/tmp")
from chk_g import *
rx=re.compile(r"deck|дек|甲板|掌机",re.I); rx2=re.compile(r"\b(1[0-9]|2[0-9]|3[0-9]|4[0-9]|5[0-9]|60)\s*(-\s*\d+\s*)?(fps|FPS|frames|кадр|帧|幀)",re.I)
for r in rows:
    if r.get("n") and rx.search(r["text"]) and rx2.search(r["text"]):
        m=rx2.search(r["text"]); print(r["n"],r["date"],r["text"][max(0,m.start()-120):m.end()+80].replace("\n"," "))
