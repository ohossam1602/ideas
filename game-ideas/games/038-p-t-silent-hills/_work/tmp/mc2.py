import re,sys
L=open(sys.argv[1],encoding="utf-8").read().split("\n")
idx=[i for i,l in enumerate(L) if re.match(r"^(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d{1,2}, \d{4}$",l.strip())]
k=0
for n,i in enumerate(idx):
    end=idx[n+1] if n+1<len(idx) else len(L)
    blk=[x.strip() for x in L[i:end] if x.strip()]
    if any("SPOILER ALERT" in x for x in blk): continue
    date=blk[0]; score=blk[1]
    body=[x for x in blk[3:] if not x.startswith("PlayStation 4") and not x.startswith("Showing")]
    text=" ".join(body)
    k+=1
    print(f"R{k} [{score}] {date[-4:]}: {text}")
