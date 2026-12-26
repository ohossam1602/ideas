import json,sys
sys.stdout.reconfigure(encoding="utf-8")
want=sys.argv[2:]; lim=int(sys.argv[1])
rows={}
for l in open("D:/Omar Games/games/037-five-nights-at-freddys/_work/reviews/raw.jsonl",encoding="utf-8"):
    r=json.loads(l); rows[r["n"]]=r
for n in want:
    r=rows[n]; print("##",n,r["date"],r["language"],"h",r["hours_then"],"helpful",r["helpful"]); print(r["text"][:lim]); print()
