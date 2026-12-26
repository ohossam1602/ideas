import json,re,glob,os,sys
sys.stdout.reconfigure(encoding="utf-8")
R={}
for l in open("reviews/raw.jsonl",encoding="utf-8"):
    d=json.loads(l); R[d["n"]]=d["text"]
def norm(s): 
    s=s.lower().replace("’","'").replace("‘","'").replace("“",'"').replace("”",'"')
    s=re.sub(r"[\"'*_\s]+"," ",s)
    return s.strip()
NR={k:norm(v) for k,v in R.items()}
total=bad=0
for f in sorted(glob.glob("../[0-9]*.md")):
    for i,line in enumerate(open(f,encoding="utf-8"),1):
        ids=re.findall(r"\b([PN]\d{1,4})\b",line)
        if not ids: continue
        missing=[x for x in ids if x not in R]
        if missing: print(os.path.basename(f),i,"UNKNOWN ID",missing)
        for q in re.findall(r'"([^"]{8,})"',line):
            if len(q.split())<4: continue
            total+=1
            parts=[norm(p) for p in re.split(r"\.\.\.|\[[^\]]*\]",q) if len(p.split())>=3]
            if not all(any(p.strip(" .!?,") in NR.get(x,"") for x in ids) for p in parts):
                hits=[k for k,v in NR.items() if parts and parts[0].strip(" .!?,") in v][:4]
                bad+=1; print(os.path.basename(f),i,ids,"|",q[:90],"| found in:",hits)
print("quotes with cites",total,"not in cited",bad)
