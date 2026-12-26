import json
P=[("launch to 30 Nov 2022","2022-11-01","2022-11-30"),("1 to 15 Dec 2022 (after Patch 1)","2022-12-01","2022-12-15"),("16 to 31 Dec 2022 (after Patch 2)","2022-12-16","2022-12-31"),("1 Jan to 11 Apr 2023","2023-01-01","2023-04-11"),("12 Apr to 30 Aug 2023 (after Patch 3)","2023-04-12","2023-08-30"),("31 Aug to 31 Dec 2023 (after Patch 4)","2023-08-31","2023-12-31")]
rows=[json.loads(l) for l in open("reviews/raw.jsonl",encoding="utf-8",errors="replace")]
print(len(rows), sorted(rows[0].keys()))
for name,a,b in P:
    s=[d for d in rows if a<=str(d.get("date",""))<=b]
    def pos(d):
        v=d.get("kind")=="positive"
        return bool(v)
    p=sum(pos(d) for d in s)
    print(name,len(s),p, round(100*p/len(s)) if s else None)
