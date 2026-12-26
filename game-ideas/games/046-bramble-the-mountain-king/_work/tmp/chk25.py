import re,glob,sys
sys.stdout.reconfigure(encoding="utf-8",errors="replace")
for f in sorted(glob.glob(r"D:/Omar Games/games/046-bramble-the-mountain-king/[01]*.md")):
    for ln,line in enumerate(open(f,encoding="utf-8"),1):
        parts=line.split('"')
        for q in parts[1::2]:
            q=q.strip()
            n=len(re.findall(r'[.!?…]+(?=\s+\S)',q))+1
            if n>=3 and len(q.split())>5: print(f.split('\\')[-1],ln,n,q[:220])
print("done")
