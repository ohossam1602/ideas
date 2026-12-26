import csv,sys
rows=[l.rstrip("\n").split("\t") for l in open(sys.argv[1],encoding="utf8") if l[:2]=="20"]
def pc(r): p,n=int(r[1]),int(r[2]); return 100*p/(p+n)
for a,b in (("2014","2022"),("2023","2023"),("2024","2026")):
    sel=[(r[0][:7],pc(r)) for r in rows if a<=r[0][:4]<=b]
    print(a,b,len(sel),"months; >=90:",sum(x>=90 for _,x in sel),"; 85-92:",sum(84.5<=x<=92.5 for _,x in sel),"; min",min(sel,key=lambda t:t[1]),"max",max(sel,key=lambda t:t[1]))
for y in range(2014,2027):
    p=sum(int(r[1]) for r in rows if r[0][:4]==str(y)); n=sum(int(r[2]) for r in rows if r[0][:4]==str(y)); print(y,p,n,"%.1f"%(100*p/(p+n)))
