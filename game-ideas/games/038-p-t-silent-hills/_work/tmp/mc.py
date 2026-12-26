import re,sys
t=open(sys.argv[1],encoding="utf-8").read()
L=t.split("\n")
# reviews: a line with a date like 'Sep 23, 2014' followed by score
dates=[(i,l.strip()) for i,l in enumerate(L) if re.match(r"^(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d{1,2}, \d{4}$",l.strip())]
print(len(dates),"dated blocks")
for n,(i,d) in enumerate(dates):
    end=dates[n+1][0] if n+1<len(dates) else len(L)
    blk=[x.strip() for x in L[i:end] if x.strip()]
    score=next((x for x in blk[1:6] if re.fullmatch(r"\d{1,2}",x)),"?")
    spoil=any("SPOILER ALERT" in x for x in blk)
    print(n+1,d,score,"SPOILER" if spoil else "")
