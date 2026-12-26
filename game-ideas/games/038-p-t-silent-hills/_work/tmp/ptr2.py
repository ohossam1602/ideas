import json,re,collections
base="D:/Omar Games/games"
pat=re.compile(r"(?<![A-Za-z])(P\.?T\.?|p\.t\.?|P\.t\.?|[Pp]layable [Tt]easer|[Ss]ilent [Hh]ills)(?![A-Za-z])")
for folder in ("043-visage","044-madison"):
    tot=collections.Counter(); hit=collections.Counter(); eng=0
    keys=None
    for line in open(f"{base}/{folder}/_work/reviews/raw.jsonl",encoding="utf-8"):
        d=json.loads(line)
        txt=str(d.get("text") or d.get("review") or "")
        tot[d["kind"]]+=1
        if pat.search(txt):
            hit[d["kind"]]+=1
            if d.get("language")=="english": eng+=1
    print(folder,dict(tot),dict(hit),"english hits",eng)
