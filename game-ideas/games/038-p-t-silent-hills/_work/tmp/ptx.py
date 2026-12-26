import re, sys, glob, collections
base = "D:/Omar Games/games"
pat = re.compile(r"(?<![A-Za-z])(P\.?T\.?|p\.t\.?|P\.t\.?|[Pp]layable [Tt]easer|[Ss]ilent [Hh]ills)(?![A-Za-z])")
out=[]
langs=collections.Counter()
for folder,tag in (("043-visage","V"),("044-madison","M")):
    for kind in ("positive","negative"):
        for f in sorted(glob.glob(f"{base}/{folder}/_work/reviews/{kind}-*.txt")):
            t=open(f,encoding="utf-8").read()
            for p in re.split(r"(?m)^(?=\[[PN]\d+ \|)",t):
                m=re.match(r"\[([PN]\d+) \| ([0-9-]+) \| ([^|]*) \| ([a-z]+)",p)
                if not m or not pat.search(p): continue
                rid,date,hours,lang=m.groups()
                langs[lang]+=1
                body=" ".join(p.split("]",1)[1].split())
                out.append((tag,rid,date,lang,body))
print(len(out), dict(langs), file=sys.stderr)
for tag,rid,date,lang,body in out:
    if lang!="english": continue
    hits=[x for x in pat.finditer(body)]
    seg=[]; last=-1
    for h in hits[:2]:
        a=max(0,h.start()-120); b=min(len(body),h.end()+140)
        if a<=last: continue
        seg.append(body[a:b]); last=b
    print(f"{tag}{rid} {date}: " + " … ".join(seg))
