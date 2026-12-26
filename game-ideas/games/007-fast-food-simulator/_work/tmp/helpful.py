import json,re,glob,sys
sys.stdout.reconfigure(encoding="utf-8")
B="D:/Omar Games/games/007-fast-food-simulator/"
rows=[json.loads(l) for l in open(B+"_work/reviews/raw.jsonl",encoding="utf-8")]
rows=[r for r in rows if r.get("n")]
def norm(s):
    s=s.replace("\u2019","'").replace("\u201c",'"').replace("\u201d",'"').replace("\xa0"," ")
    return re.sub(r"\s+"," ",s).lower()
T=[(norm(r["text"]),r) for r in rows]
for p in sorted(glob.glob(B+"0*.md")+glob.glob(B+"1*.md")):
    t=open(p,encoding="utf-8").read()
    for line in t.split("\n"):
        if not re.search(r"\d+ (helpful|votes)",line): continue
        qs=[(m.start(),m.end(),m.group(1)) for m in re.finditer(r'"([^"]{6,})"',line)]
        nums=[(m.start(),m.group(1),m.group(0)) for m in re.finditer(r"(\d+)(?:, \d+)*(?: and \d+)? (?:helpful|votes)",line)]
        print("##",p[-32:-3],"|",line[:110])
        for s,e,q in qs:
            key=norm(q).rstrip(".!? ")
            hit=[r for tx,r in T if key in tx]
            print("   q:",q[:60],"->",[(r["n"],r["helpful"]) for r in hit][:3])
