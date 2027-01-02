import re,json,pathlib,sys
B=pathlib.Path("/home/user/gmwork/games/036-amnesia-the-dark-descent")
R={}
for l in (B/"_work/reviews/raw.jsonl").read_text("utf-8").splitlines():
    r=json.loads(l)
    if r.get("n"): R[r["n"]]=r
refs={}
for f in sorted(B.glob("[01]*.md")):
    for i,l in enumerate(f.read_text("utf-8").splitlines(),1):
        for m in re.finditer(r"\b[NP]\d{1,4}\b",l):
            refs.setdefault(m.group(),[]).append((f.name[:2],i,l[max(0,m.start()-170):m.end()+90]))
a=int(sys.argv[1]);b=int(sys.argv[2]);w=int(sys.argv[3])
ks=sorted(refs,key=lambda k:(k[0],int(k[1:])))[a:b]
for k in ks:
    r=R.get(k)
    print("=====",k,r and (r["date"],r["language"],r["hours_then"],"h",r["helpful"]))
    for x in refs[k]: print("  >>",x[0],x[1],x[2])
    if r: print("  TXT:",re.sub(r"\s+"," ",r["text"])[:w], "[...%d]"%len(r["text"]) if len(r["text"])>w else "")
