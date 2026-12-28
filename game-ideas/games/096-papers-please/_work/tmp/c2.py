import re,collections,statistics
def load(p):
    d={}
    for l in open(p,encoding="utf-8"):
        m=re.match(r"(\d+)\s+(\S+)",l)
        if m: d[int(m[1])]=m[2]
    return d
N=load("tmp/codes-neg.txt");P=load("tmp/codes-pos.txt")
meta={}
for l in open("tmp/all.txt",encoding="utf-8"):
    m=re.match(r"\[([NP])(\d+) (\d\d)-(\d\d) ([\d.]+)h (\w+)( REF)?",l)
    meta[(m[1],int(m[2]))]=(int(m[3]),float(m[5]),m[6],bool(m[7]))
print(len(meta))
for ch in "BWDTUMGSIXPEKYCVRZLA":
    ids=[k for k,v in N.items() if ch in v]
    y=collections.Counter(meta[("N",k)][0] for k in ids)
    print(ch,len(ids),"med h",statistics.median(meta[("N",k)][1] for k in ids),"17-22/23+:",sum(v for a,v in y.items() if 17<=a<=22),sum(v for a,v in y.items() if a>=23),dict(sorted(y.items())))
print("all N per yr",sorted(collections.Counter(meta[("N",k)][0] for k in N).items()))
print("all P per yr",sorted(collections.Counter(meta[("P",k)][0] for k in P).items()))
print("BW",sum(1 for v in N.values() if set(v)&set("BW")), "langs N",collections.Counter(meta[("N",k)][2] for k in N).most_common(8),"P",collections.Counter(meta[("P",k)][2] for k in P).most_common(8))
for s,d in(("N",N),("P",P)):
    h=[meta[(s,k)][1] for k in d]; print(s,"median h",statistics.median(h),"<1h",sum(x<1 for x in h),"<2h",sum(x<2 for x in h),">20",sum(x>20 for x in h))
print({ch:sum(ch in v for v in P.values()) for ch in "rtfugsbi"})
print("P any drawback",sum(1 for v in P.values() if set(v)&set("rtfugsbi")))
