import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
P="D:/Omar Games/games/007-fast-food-simulator/_work/reviews/raw.jsonl"
rows=[json.loads(l) for l in open(P,encoding="utf-8")]
rows=[r for r in rows if r.get("n")]
for k in "PN":
    print(k,[(r["n"],r["helpful"],r["text"][:50].replace("\n"," ")) for r in sorted([r for r in rows if r["n"][0]==k],key=lambda r:-r["helpful"])[:14]])
rx=re.compile(r"\bclean(ing)?\b|打扫|打掃|清洁|清潔|청소|putzen|sauber|nettoy|limpi|limpe|убор|убир|temizl|掃除",re.I)
for r in rows:
    if r["n"][0]=="P":
        m=rx.search(r["text"])
        if m:
            t=r["text"].replace("\n"," "); print(r["n"],r["helpful"],"|",t[max(0,m.start()-80):m.end()+80])
