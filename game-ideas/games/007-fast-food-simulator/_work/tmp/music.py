import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
P="D:/Omar Games/games/007-fast-food-simulator/_work/reviews/raw.jsonl"
rows=[json.loads(l) for l in open(P,encoding="utf-8")]
rows=[r for r in rows if r.get("n")]
rx=re.compile(r"music|\bradio\b(?! silen)|音乐|音樂|노래|음악|musik|musique|música|музык|müzik|muzyk|muziek|BGM|音楽|spotify|songs?\b",re.I)
for k in "NP":
    c=0
    for r in rows:
        if r["n"][0]==k:
            m=rx.search(r["text"])
            if m:
                c+=1; t=r["text"].replace("\n"," "); print(r["n"],r["date"],r["language"],"|",t[max(0,m.start()-110):m.end()+110])
    print("==",k,c)
