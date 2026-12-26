import io,re,glob
t=io.open(glob.glob("_work/pages/wemod-com-cheats*achievements*.txt")[0],encoding="utf-8").read()
lines=[l.strip() for l in t.split("\n") if l.strip()]
i=next(k for k,l in enumerate(lines) if l.startswith("### 93 achievements"))
src={}
j=i+1
while j+2<len(lines):
    name,desc,pct=lines[j],lines[j+1],lines[j+2]
    if re.match(r"^\d+%$",pct): src[name.lower()]=int(pct[:-1]); j+=3
    else: j+=1
print("parsed",len(src))
s=io.open("02-content.md",encoding="utf-8").read()
sec=s[s.index("## 15."):s.index("## 16.")]
roman=["I","II","III","IV","V"]
bad=0; seen=set()
for row in sec.split("\n"):
    m=re.match(r"\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*([\d, /]+)\s*\|",row)
    if not m: continue
    names,pcts=m.group(1),[int(x) for x in re.findall(r"\d+",m.group(3))]
    # expand names
    mm=re.match(r"^(.*?)\s+((?:I|II|III|IV|V)(?:\s*,\s*(?:I|II|III|IV|V))+)$",names)
    if mm: ns=[mm.group(1)+" "+r.strip() for r in mm.group(2).split(",")]
    else: ns=[n.strip() for n in re.split(r"\s*/\s*|\s*,\s*",names) if n.strip()]
    if len(ns)!=len(pcts):
        print("CHECK",names,ns,pcts); continue
    for n,p in zip(ns,pcts):
        k=n.lower(); seen.add(k)
        if k not in src: print("NOTFOUND",n,p); bad+=1
        elif src[k]!=p: print("DIFF",n,"file",p,"source",src[k]); bad+=1
print("bad",bad,"rows names",len(seen))
missing=[k for k in src if k not in seen]
print("source names not in table:",len(missing),missing[:60])
