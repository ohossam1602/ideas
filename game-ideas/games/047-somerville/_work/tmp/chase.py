import json,re
rows=[json.loads(l) for l in open("reviews/raw.jsonl",encoding="utf-8",errors="replace")]
r=re.compile(r"\bchas(e|es|ed|ing)\b",re.I)
for d in rows:
    t=d.get("text") or ""
    if d["kind"].startswith("neg") and d.get("n") and d.get("language")=="english":
        m=r.search(t)
        if m: print(d["n"],"|",t[max(0,m.start()-120):m.end()+180].replace("\n"," ").encode("ascii","replace").decode())
