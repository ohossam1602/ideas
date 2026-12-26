import json,sys
sys.stdout.reconfigure(encoding="utf-8")
d=json.load(open("D:/Omar Games/games/037-five-nights-at-freddys/_work/cand.json",encoding="utf-8"))
for c in d:
    n=int(c["id"][1:])
    if n>=int(sys.argv[1]):
        print(c["id"],c["w"],"x",c["h"],"sheet",c.get("sheet"),"kept:",c.get("kept","-"),"|",c.get("page","")[:90])
