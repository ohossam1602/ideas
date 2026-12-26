import io,re
idx=io.open("images/index.md",encoding="utf-8").read().split("\n")
s=io.open("12-sources.md",encoding="utf-8").read()
have=set(u.rstrip(').,;') for u in re.findall(r'https?://[^\s|)\]]+',s))
rows={}
for l in idx:
    m=re.match(r"\| (\d{3})-[^|]*\|",l)
    if not m: continue
    u=re.findall(r'https?://[^\s|]+',l)
    if not u: continue
    u=u[-1].rstrip(').,;')
    if u in have: continue
    rows.setdefault(u,[]).append(m.group(1))
out=["## Pages that only gave pictures","","The pictures were taken from these pages (credited the same way in `images/index.md`), read on 2026-12-25.","","| Address | What came from it |","|---|---|"]
for u,n in rows.items():
    kind="Steam community screenshot" if "sharedfiles" in u else "Steam news post"
    out.append("| %s | %s: picture%s %s |"%(u,kind,"" if len(n)==1 else "s",", ".join(n)))
block="\n".join(out)+"\n\n"
a="## Wrong pages (not used)"
assert s.count(a)==1
s=s.replace(a,block+a)
io.open("12-sources.md","w",encoding="utf-8",newline="\n").write(s)
print(len(rows),"added")
