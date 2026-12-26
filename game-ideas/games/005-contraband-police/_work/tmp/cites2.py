import io,re,json,glob
R={}
for l in io.open("_work/reviews/raw.jsonl",encoding="utf-8"):
    r=json.loads(l)
    if r['n']: R[r['n']]=r
def norm(t): return re.sub(r"(?<=\d)[, ](?=\d{3})","",t)
out=[]
for f in sorted(glob.glob("0*.md")+glob.glob("1*.md")):
    for i,line in enumerate(io.open(f,encoding="utf-8"),1):
        for m in re.finditer(r"\(([^()]*\b[NP]\d{1,4}\b[^()]*)\)",line):
            ids=re.findall(r"\b([NP]\d{1,4})\b",m.group(1))
            # the sentence before the bracket
            pre=line[:m.start()]
            s=re.split(r"(?<=[.!?|;])\s+",pre.strip())
            claim=s[-1] if s else pre
            claim=norm(claim)
            nums=[n for n in re.findall(r"\d+",claim) if len(n)>=2 and n not in ("2023","2024","2025","2026")]
            if not nums: continue
            txt=norm(" ".join(R[x]['text'] for x in ids if x in R))
            miss=[n for n in nums if n not in txt]
            if miss and len(miss)==len(nums): out.append((f[:2],i,ids,nums,claim[-170:]))
for o in out: print(o[0],o[1],o[2],o[3],"|",o[4])
print(len(out))
