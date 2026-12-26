import json,sys,re
sys.stdout.reconfigure(encoding="utf-8")
F=r"D:/Omar Games/games/032-kebab-chefs-restaurant-simulator/_work/reviews/raw.jsonl"
R={}
for l in open(F,encoding="utf-8"):
    r=json.loads(l); R[r["n"]]=r
def show(ids,width=600,find=None):
    for i in ids:
        r=R.get(i)
        if not r: print("##",i,"MISSING"); continue
        t=r["text"].replace("\n"," ")
        if find:
            m=re.search(find,t,re.I)
            if m:
                a=max(0,m.start()-width//2); t=("..." if a else "")+t[a:a+width]
            else: t=t[:width]
        else: t=t[:width]
        print(f"## {i} {r['kind'][:3]} {r['date']} h={r['hours_then']}/{r['hours_total']} {r['language']} helpful={r['helpful']} ref={r['refunded']} :: {t}")
if __name__=="__main__":
    w=int(sys.argv[2]) if len(sys.argv)>2 else 600
    show(sys.argv[1].split(","),w)
