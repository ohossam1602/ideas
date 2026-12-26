import re, sys, glob
base="D:/Omar Games/games"
qs=["we knew nothing","reacted and mutated","only so much you can do with the premise","make a new game","completely frustrating parts","nothing more than a 30 minute teaser","Still pull out the P.T. demo","without being a little creeped out","exhilarating and horrifying experiences","quite understand why PT"]
files=[]
for folder in ("043-visage","044-madison"):
    files+=sorted(glob.glob(f"{base}/{folder}/_work/reviews/*-*.txt"))
for q in qs:
    hits=[]
    for f in files:
        t=open(f,encoding="utf-8").read()
        for p in re.split(r"(?m)^(?=\[[PN]\d+ \|)",t):
            body=" ".join(p.split())
            i=body.lower().find(q.lower())
            if i>=0:
                hits.append((f.split("/games/")[1][:3], body[:60], body[max(0,i-200):i+len(q)+120]))
    print("==",q,len(hits))
    for h in hits[:2]:
        print("  ",h[0],h[1],"||",h[2])
