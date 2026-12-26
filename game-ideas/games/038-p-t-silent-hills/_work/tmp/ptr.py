import json, re
base="D:/Omar Games/games"
qs=["only so much you can do with the premise","completely frustrating parts","nothing left to do"]
for folder in ("043-visage","044-madison"):
    n=0
    for line in open(f"{base}/{folder}/_work/reviews/raw.jsonl",encoding="utf-8"):
        d=json.loads(line)
        t=" ".join(str(d.get("text") or d.get("review") or "").split())
        for q in qs:
            i=t.lower().find(q)
            if i>=0:
                print(folder[:3], {k:d[k] for k in d if k not in ("text","review")}, "||", t[max(0,i-250):i+len(q)+80])
