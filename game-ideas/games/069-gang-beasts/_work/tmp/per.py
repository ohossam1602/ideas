import json,re
R={}
for l in open("../reviews/raw.jsonl"):
    r=json.loads(l)
    if r.get("n"):R[r["n"]]=r
P=[("2014-2016","2014","2016-12-21"),("2016-12..2018","2016-12-21","2019"),("2019-2021","2019","2022"),("2022-2025-07","2022","2025-08"),("2025-08..","2025-08","2028")]
def b(d):
    for n,a,z in P:
        if a<=d<z:return n
tot={h:{n:0 for n,_,_ in P} for h in "NP"}
for n,r in R.items(): tot[n[0]][b(r["date"])]+=1
print(tot)
t=open("../counts.md").read()
for m in re.finditer(r"## (\w+): .*?\n(.*?)\n",t):
    c={n:0 for n,_,_ in P}
    for x in m[2].split(): c[b(R[x]["date"])]+=1
    h=m[2].split()[0][0]
    print(m[1],[f"{c[n]} ({100*c[n]//tot[h][n]}%)" for n,_,_ in P])
