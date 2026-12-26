import json,io,sys,re,glob,statistics
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
keep=set()
for f in glob.glob("reviews/*-*.txt"):
    for line in open(f,encoding="utf-8"):
        m=re.match(r"\[([NP]\d+) \|",line)
        if m: keep.add(m.group(1))
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
R=[r for r in R if r["n"] in keep]
neg=[r for r in R if r["kind"]=="negative"]
print("neg refunded",sum(1 for r in neg if r.get("refunded")),"of",len(neg))
for a,b in ((0,1),(1,2),(2,4),(4,8),(8,20),(20,10**6)):
    print(f"neg played {a}-{b} h:",sum(1 for r in neg if a<=r["hours_then"]<b))
rx=re.compile(r"\bdlc\b|DLC",re.I)
c=[r for r in neg if rx.search(r["text"]) and len(r["text"])<200]
print("short dlc quotes:")
for r in c[:12]: print(r["n"],r["language"],r["text"].replace("\n"," ")[:200])
for pat in (r"(too|very|so|super|way) easy", r"(pick|picked) up|throw"):
    print("==",pat)
    for r in [x for x in neg if x["language"]=="english" and re.search(pat,x["text"],re.I) and len(x["text"])<260][:7]:
        print(r["n"],r["text"].replace("\n"," ")[:260])
