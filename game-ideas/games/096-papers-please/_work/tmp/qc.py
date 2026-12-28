import re,sys
d={}
for l in open("tmp/codes-neg.txt",encoding="utf-8"):
    m=re.match(r"(\d+)\s+(\S+)",l)
    if m: d[int(m[1])]=m[2]
ch=sys.argv[1]; mx=int(sys.argv[2]); n=int(sys.argv[3])
i=0
for l in open("tmp/all.txt",encoding="utf-8"):
    m=re.match(r"\[N(\d+) .*?eng.*?\] (.*)",l)
    if m and ch in d[int(m[1])] and 40<len(m[2])<mx:
        print(l.strip()); i+=1
        if i>=n: break
