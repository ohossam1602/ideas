import re,sys
d={}
for l in open("tmp/codes-neg.txt",encoding="utf-8"):
    m=re.match(r"(\d+)\s+(\S+)",l)
    if m: d[int(m[1])]=m[2]
ch=sys.argv[1]; ylo=int(sys.argv[2]); L=int(sys.argv[3])
for l in open("tmp/all.txt",encoding="utf-8"):
    m=re.match(r"\[N(\d+) (\d\d)-",l)
    if m and ch in d[int(m[1])] and int(m[2])>=ylo: print(l.strip()[:L])
