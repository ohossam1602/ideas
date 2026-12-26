import io,re
src=io.open("_work/tmp/sources-list.md",encoding="utf-8",errors="replace").read().splitlines()
status={}
def norm(u):
    u=u.strip().rstrip("/.,)").lower()
    u=re.sub(r"^https?://(www\.)?","",u)
    return u
for line in src:
    m=re.match(r"\|\s*(https?://\S+)\s*\|\s*([^|]*)\|\s*([^|]*)\|",line)
    if not m: continue
    u,d,a=m.groups()
    status.setdefault(norm(u),set()).add(a.strip())
doc=io.open("12-sources.md",encoding="utf-8").read()
urls=re.findall(r"https?://[^\s|`)]+",doc)
for u in urls:
    n=norm(u)
    st=status.get(n)
    if st is None:
        # prefix match
        c=[k for k in status if k.startswith(n) or n.startswith(k)]
        st=set().union(*[status[k] for k in c]) if c else None
    if not st or "OK" not in st:
        print(u[:140], st)
