import json,sys
ids=sys.argv[1:]
d={}
for l in open("_work/reviews/raw.jsonl",encoding="utf-8"):
    r=json.loads(l); d[r["n"]]=r
for i in ids:
    r=d[i]; print("=====",i,r["date"],r["language"],r["hours_then"],"helpful",r["helpful"],len(r["text"])); print(r["text"][:3800])
