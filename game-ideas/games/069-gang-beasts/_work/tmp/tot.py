import re,json,collections
B="/home/claude/gmwork/games/069-gang-beasts/_work/"
t=open(B+"counts.md").read(); S=collections.defaultdict(set)
for m in re.finditer(r"^## ([DL]\d+): .*?\n(.*?)\n",t,re.M): S[m[1]]=set(int(x[1:]) for x in m[2].split())
A=collections.defaultdict(set);X=collections.defaultdict(set)
for l in open(B+"tmp/add.txt"):
    p=l.split()
    if not p: continue
    for x in p[1:]:
        (X if x[0]=="-" else A)[p[0]].add(int(x.lstrip("-")))
D={}
for l in open(B+"reviews/raw.jsonl"):
    r=json.loads(l)
    if r.get("n"): D[r["n"]]=r["date"][:10]
P=[("2014-16","2014","2016-12-21"),("-2018","2016-12-21","2019"),("2019-21","2019","2022"),("2022-25.7","2022","2025-08"),("25.8-","2025-08","2028")]
def fin(k): return (S[k]|A[k])-X[k]
def per(s,h): return [sum(1 for n in s if a<=D[f"{h}{n}"]<z) for _,a,z in P]
if __name__=="__main__":
    print("base N",per(range(1,1001),"N"))
    for k in sorted(set(S)|set(A),key=lambda x:(x[0],int(x[1:]))):
        h="N" if k[0]=="D" else "P"
        new=A[k]-S[k]
        print(k,"old",len(S[k]),"new",len(fin(k)),"per",per(fin(k),h),"dup",len(A[k]&S[k]),"exnot",X[k]-S[k])
