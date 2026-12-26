import re,sys
p=r"D:/Omar Games/games/032-kebab-chefs-restaurant-simulator/_work/steam/news.md"
t=open(p,encoding="utf-8").read()
secs=re.split(r"(?m)^### ",t)[1:]
w=int(sys.argv[1]); mx=int(sys.argv[2])
for pat in sys.argv[3:]:
    print("##",pat); n=0
    for s in reversed(secs):   # oldest first
        d=s[:10]
        for m in re.finditer(pat,s,re.I):
            a=max(0,m.start()-w); b=min(len(s),m.end()+w)
            print(" ",d,"|",re.sub(r"\s+"," ",s[a:b]).replace("[/*]","")); n+=1
            if n>=mx: break
        if n>=mx: break
