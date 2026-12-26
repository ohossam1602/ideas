import json, sys
ids=sys.argv[1:]
want=set(ids); got={}
with open(r"D:/Omar Games/games/042-limbo/_work/reviews/raw.jsonl",encoding="utf-8") as f:
    for line in f:
        d=json.loads(line)
        if d.get("n") in want: got[d["n"]]=d
for i in ids:
    d=got.get(i)
    if not d: print(i,"NOT FOUND"); continue
    t=(d.get("text") or d.get("review") or "").replace("\n"," ")
    print(i, d.get("language") or d.get("lang"), d.get("votes_up", d.get("helpful")), len(t), "|", t[:int(__import__('os').environ.get('CUT','500'))])
