import re,glob,os
def norm(s): return re.findall(r"[a-z0-9]+",s.lower().replace("’","'"))
src={}
for f in glob.glob("D:/Omar Games/games/054-granny/_work/pages/*.txt")+glob.glob("D:/Omar Games/games/054-granny/_work/steam/*.md"):
    w=norm(open(f,encoding="utf-8",errors="ignore").read())
    for i in range(len(w)-8):
        src.setdefault(tuple(w[i:i+9]),os.path.basename(f))
hits=[]
for f in sorted(glob.glob("D:/Omar Games/games/054-granny/[01]*.md")):
    for ln,line in enumerate(open(f,encoding="utf-8"),1):
        if line.startswith("|") and "http" in line: continue
        text=re.sub(r'"[^"]*"','',line)
        text=re.sub(r'`[^`]*`','',text)
        text=re.sub(r'https?://\S+','',text)
        w=norm(text)
        i=0
        while i<len(w)-8:
            k=tuple(w[i:i+9])
            if k in src:
                j=i+9
                while j<len(w) and tuple(w[j-8:j+1]) in src: j+=1
                hits.append((os.path.basename(f),ln,j-i," ".join(w[i:j]),src[k])); i=j
            else: i+=1
for h in hits: print(h[0],h[1],h[2],"|",h[3][:160],"|",h[4][:50])
print(len(hits))
