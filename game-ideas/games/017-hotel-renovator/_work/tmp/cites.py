import json,re,glob,os,sys,collections
sys.stdout.reconfigure(encoding="utf-8")
R={}
for l in open("reviews/raw.jsonl",encoding="utf-8"):
    d=json.loads(l); R[d["n"]]=d
C=collections.defaultdict(list)
for f in sorted(glob.glob("../[0-9]*.md")):
    b=os.path.basename(f)[:2]
    for i,line in enumerate(open(f,encoding="utf-8"),1):
        for x in re.findall(r"\b([PN]\d{1,4})\b",line):
            C[x].append(f"{b}:{i}")
ids=sorted(C,key=lambda k:(k[0],int(k[1:])))
print(len(ids),"unique ids;",sum(len(R[x]["text"]) for x in ids if x in R),"chars")
for f in ["00","01","02","03","04","05","06","07","08","09","10","11","12"]:
    print(f,sum(1 for x in ids if any(v.startswith(f+":") for v in C[x])),end="; ")
