import re,sys,pathlib
base=pathlib.Path(r"D:\Omar Games\games\059-goat-simulator")
wiki=(base/"_work/pages/goatsimulator-wiki-gg-wiki-achievement-9059f.txt").read_text(encoding="utf-8",errors="replace").splitlines()
names=[]
for l in wiki:
    if l.startswith("## Goat Simulator 3"): break
    if l.startswith("| | "):
        p=[x.strip() for x in l.split("|")]
        if len(p)>3 and p[2]!="Name": names.append(p[2])
man="\n".join((base/f).read_text(encoding="utf-8",errors="replace") for f in [p.name for p in base.glob("*.md") if not p.name.startswith("12")]).lower()
def norm(s): return re.sub(r"[^a-z0-9]+"," ",s.lower()).strip()
man_n=norm(man)
found=[n for n in names if norm(n) and norm(n) in man_n]
missing=[n for n in names if n not in found]
print("achievement rows on wiki:",len(names),"| named somewhere in manual:",len(found),"| not named:",len(missing))
print("FOUND:",found)
print("MISSING sample:",missing[:60])
