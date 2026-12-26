import re,pathlib
B=pathlib.Path(r"D:/Omar Games/games/060-squirrel-with-a-gun")
have={int(p.name[:3]) for p in (B/"images").glob("[0-9][0-9][0-9]-*")}
bad=[]
for f in sorted(B.glob("[01][0-9]-*.md")):
    t=f.read_text("utf-8")
    for a,b in re.findall(r"`(\d{3})`\s+to\s+`(\d{3})`",t):
        for n in range(int(a),int(b)+1):
            if n not in have: bad.append((f.name,"range",a,b,n))
    for n in re.findall(r"`(\d{3})`",t):
        if int(n) not in have: bad.append((f.name,"ref",n))
    for n in re.findall(r"[Pp]ictures? (\d{3})\b",t):
        if int(n) not in have: bad.append((f.name,"word",n))
print(len(have),"pictures;",bad or "all references exist")
