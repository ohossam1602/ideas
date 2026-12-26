import re,glob
base="D:/Omar Games/games"
pat=re.compile(r"(?<![A-Za-z])(P\.?T\.?|p\.t\.?|P\.t\.?|[Pp]layable [Tt]easer|[Ss]ilent [Hh]ills)(?![A-Za-z])")
mine={}
for folder,tag in (("043-visage","Visage"),("044-madison","MADiSON")):
    for f in glob.glob(f"{base}/{folder}/_work/reviews/*-*.txt"):
        if "rest-" in f: continue
        for p in re.split(r"(?m)^(?=\[[PN]\d+ \|)",open(f,encoding="utf-8").read()):
            m=re.match(r"\[([PN]\d+) \|",p)
            if m and pat.search(p): mine[(tag,m.group(1))]=1
t=open(base+"/038-p-t-silent-hills/_work/pages/steam-reviews-of-visage-and-madison-that-name-p-t.txt",encoding="utf-8").read()
extra=[]; seen={}
for blk in re.split(r"(?m)^(?=## )",t)[1:]:
    m=re.match(r"## (\S+) ([PN]\d+) \|",blk)
    if not m: continue
    k=(m.group(1),m.group(2)); seen[k]=1
    if k[0]!="Amnesia" and not k[0].startswith("Amn") and k not in mine: extra.append(blk)
print("theirs",len(seen),"mine",len(mine),"theirs not mine",len(extra),"mine not theirs",len([k for k in mine if k not in seen]))
for b in extra[:8]:
    lines=b.split("\n"); body=" ".join(lines[1:])
    m=re.search(r"(?i)p\.?t\.?(?![a-z])|silent|teaser",body)
    print(lines[0][:80],"::",body[max(0,(m.start() if m else 0)-80):(m.start() if m else 0)+80])
