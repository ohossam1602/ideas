import json
base="D:/Omar Games/games"
for f,qs in (("043-visage",["reacted and mutated","nothing more than a 30 minute teaser","we knew nothing","make a new game","quite understand why PT","without being a little creeped","Still pull out the P.T"]),("044-madison",["exhilarating and horrifying","completely frustrating parts"])):
    for l in open(f"{base}/{f}/_work/reviews/raw.jsonl",encoding="utf-8"):
        d=json.loads(l)
        t=" ".join(str(d.get("text") or d.get("review") or "").split())
        for q in qs:
            if q.lower() in t.lower(): print(f[:3],d["n"],d["date"],d["kind"],"|",q)
