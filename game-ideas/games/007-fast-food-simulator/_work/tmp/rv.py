import json,sys
P="D:/Omar Games/games/007-fast-food-simulator/_work/reviews/raw.jsonl"
rows=[json.loads(l) for l in open(P,encoding="utf-8")]
sys.stdout.reconfigure(encoding="utf-8")
a=sys.argv[1:]
if a[0]=="dev":
    for r in rows:
        if r.get("developer_answer"):
            print("==",r["n"],r["date"],r["language"],"|",r["text"][:300].replace("\n"," "),"\n   >> DEV:",r["developer_answer"][:900].replace("\n"," "))
elif a[0]=="long":
    k=a[1]; lo=int(a[2]); hi=int(a[3]); m=int(a[4])
    for r in rows:
        if r["n"] and r["n"][0]==k and lo<=int(r["n"][1:])<=hi and len(r["text"])>=m:
            print("==",r["n"],r["date"],r["hours_then"],"h",r["language"],"helpful",r["helpful"],"len",len(r["text"]));print(r["text"]);print()
elif a[0]=="grep":
    import re
    rx=re.compile(a[1],re.I); k=a[2] if len(a)>2 else "NP"; w=int(a[3]) if len(a)>3 else 160
    c=0
    for r in rows:
        if r["n"] and r["n"][0] in k:
            for m in rx.finditer(r["text"]):
                s=max(0,m.start()-w); e=min(len(r["text"]),m.end()+w)
                print(r["n"],r["date"],"|",r["text"][s:e].replace("\n"," ")); c+=1; break
    print("matches (reviews):",c)
else:
    want=set(a)
    for r in rows:
        if r["n"] in want:
            print("==",r["n"],r["date"],r["hours_then"],"h",r["language"],"helpful",r["helpful"]);print(r["text"]);print()
