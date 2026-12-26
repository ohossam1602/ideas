import json,re,random,pathlib
base=pathlib.Path(r"D:\Omar Games\games\059-goat-simulator")
qs=[]
for f in ["08-what-players-liked.md","09-what-players-disliked.md"]:
    txt=(base/f).read_text(encoding="utf-8")
    txt=txt.split("## What the press")[0]
    for m in re.finditer(r'"([^"]{18,})"\s*\(([^)]*)\)',txt):
        qs.append((f[:2],m.group(1),m.group(2)))
random.seed()
pick=random.sample(qs,8)
R=[json.loads(l) for l in open(base/"_work/reviews/raw.jsonl",encoding="utf-8")]
def norm(s): return re.sub(r"\s+"," ",s.lower().replace("\u2019","'")).strip()
for f,q,meta in pick:
    hits=[d for d in R if norm(q.rstrip('.!?'))[:60] in norm(d.get('text') or '')]
    print(f"[{f}] {q!r} ({meta}) -> hits {len(hits)}")
    for d in hits[:2]:
        print("    ",d['n'],d['kind'],d['date'],"helpful",d['helpful'],"h",d['hours_then'],"lang",d['language'])
