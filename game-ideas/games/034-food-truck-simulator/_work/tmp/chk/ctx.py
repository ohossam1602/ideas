import json,re,sys,glob
R={}
for l in open("_work/reviews/raw.jsonl",encoding="utf-8"):
    r=json.loads(l); R[r.get("n")]=r
files={f[:2]:open(f,encoding="utf-8").read().split("\n") for f in glob.glob("[01]*.md")}
keys=sys.argv[1].split(","); maxlen=int(sys.argv[2])
for k in keys:
    r=R[k]; t=re.sub(r"\s+"," ",r["text"])
    print(f"## {k} [{r['language']},{r['date']},len {len(t)}]")
    for f in sorted(files):
        for i,line in enumerate(files[f],1):
            for m in re.finditer(r"\b"+k+r"\b",line):
                print(f"   M {f}:{i}: {line[max(0,m.start()-170):m.end()+25]}")
    print("   R:",t[:maxlen],"..." if len(t)>maxlen else "")
