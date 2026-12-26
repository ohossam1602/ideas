import json,sys
sys.stdout.reconfigure(encoding="utf-8")
d=json.load(open("D:/Omar Games/games/017-hotel-renovator/_work/cand.json",encoding="utf-8"))
for v in d:
    if v.get("sheet") in ("18","19","20","21","22","23",18,19,20,21,22,23) or not v.get("kept"):
        print(v["id"],v.get("sheet"),v["w"],v["h"],v["page"],"|",v.get("title"),"|",v.get("kept"))
