import json,re
base="D:/Omar Games/games"
pat=re.compile(r"(?<![A-Za-z])(P\.?T\.?|p\.t\.?|P\.t\.?|[Pp]layable [Tt]easer|[Ss]ilent [Hh]ills)(?![A-Za-z])")
seen=set()
for l in open("ptx.txt",encoding="utf-8"):
    m=re.match(r"([VM])([PN]\d+) ",l)
    if m: seen.add((m.group(1),m.group(2)))
n=0
for folder,tag in (("043-visage","V"),("044-madison","M")):
    for line in open(f"{base}/{folder}/_work/reviews/raw.jsonl",encoding="utf-8"):
        d=json.loads(line)
        if d.get("language")!="english" or (tag,d["n"]) in seen: continue
        t=" ".join(str(d.get("text") or d.get("review") or "").split())
        m=pat.search(t)
        if not m: continue
        n+=1
        print(f"{tag}{d['n']} {d['date'][:7]}: {t[max(0,m.start()-110):m.end()+130]}")
print("rest",n)
