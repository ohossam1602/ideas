import collections,datetime
tot=0; byyear=collections.Counter(); bygame=collections.Counter()
for line in open("D:/Omar Games/games/054-granny/_work/steam/review-history.tsv",encoding="utf-8"):
    p=line.rstrip("\n").split("\t")
    if len(p)<3 or not p[0][:4].isdigit(): continue
    y,m=int(p[0][:4]),int(p[0][5:7]); n=int(p[1])+int(p[2])
    tot+=n; byyear[y]+=n
    bygame[((y-2017)*12+(m-11))//12+1]+=n
print("total",tot)
print("calendar",{k:(v,round(100*v/tot)) for k,v in sorted(byyear.items())})
print("game year (from Nov 2017)",{k:(v,round(100*v/tot)) for k,v in sorted(bygame.items())})
