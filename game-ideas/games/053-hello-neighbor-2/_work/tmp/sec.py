import re,sys,io,glob
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
def secs(path):
    t=open(path,encoding='utf-8').read().split("View or edit this template")[0]
    out=[];stack=[]
    cur=None;buf=[]
    for line in t.splitlines():
        m=re.match(r"^(#{2,5}) (.*)",line)
        if m:
            if cur: out.append((cur,"\n".join(buf)))
            lvl=len(m.group(1)); stack=[s for s in stack if s[0]<lvl]+[(lvl,m.group(2))]
            cur=" > ".join(s[1] for s in stack); buf=[]
        else: buf.append(line)
    if cur: out.append((cur,"\n".join(buf)))
    return out
name=sys.argv[1]; pat=re.compile(sys.argv[2]); cap=int(sys.argv[3])
f=glob.glob(f"pages/helloneighbor-wiki-gg-wiki-{name}*.txt")[0]
used=0
for h,body in secs(f):
    if pat.search(h):
        body="\n".join(l for l in body.splitlines() if l.strip() and not l.startswith("[") and "Image" not in l)
        if not body: continue
        s=body[:cap-used]
        print("["+h+"]", s); used+=len(s)
        if used>=cap: break
