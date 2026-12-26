import io,re
src=io.open("_work/tmp/sources-list.md",encoding="utf-8",errors="replace").read().splitlines()
doc=io.open("12-sources.md",encoding="utf-8").read()
def norm(u):
    u=u.strip().rstrip("/").lower()
    u=re.sub(r"^https?://(www\.)?","",u)
    return u
have=norm(doc)
docl=doc.lower()
missing=[]
for line in src:
    m=re.match(r"\|\s*(https?://\S+)\s*\|\s*([^|]*)\|\s*([^|]*)\|",line)
    if not m: continue
    u,d,a=m.groups()
    n=norm(u)
    host=n.split("/")[0]
    path=n.split("/",1)[1] if "/" in n else ""
    key=path[-40:] if path else host
    if n not in docl and key not in docl:
        missing.append((a.strip(),u))
print(len(missing))
from collections import Counter
print(Counter(a for a,u in missing))
for a,u in missing:
    print(a,u[:150])
