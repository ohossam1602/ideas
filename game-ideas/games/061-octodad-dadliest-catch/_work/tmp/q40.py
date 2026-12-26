import json
c=json.load(open("D:/Omar Games/games/061-octodad-dadliest-catch/_work/cand.json",encoding="utf-8"))
for x in c:
    if x.get("kept") and x["kept"][:3] in ("100","101","102","103","104","105","106","107","108","109"):
        print(x["kept"][:3], x.get("page"), x.get("date",""), x.get("w"), x.get("h"))
