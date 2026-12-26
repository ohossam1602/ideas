import json,re
rows=[json.loads(l) for l in open("reviews/raw.jsonl",encoding="utf-8",errors="replace")]
r=re.compile(r"\b(patch(ed|es)?|updated?|updates|hotfix)\b",re.I)
for d in rows:
    t=d.get("text") or ""
    if d.get("date","")<"2022-12-01": continue
    m=r.search(t)
    if m and d.get("n"):
        print(d["n"],d["date"],d["kind"][:3],"|",t[max(0,m.start()-90):m.end()+110].replace("\n"," ").encode("ascii","replace").decode())
