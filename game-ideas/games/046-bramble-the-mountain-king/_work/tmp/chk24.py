import re,glob,io,sys
sys.stdout.reconfigure(encoding="utf-8",errors="replace")
for f in sorted(glob.glob(r"D:/Omar Games/games/046-bramble-the-mountain-king/[01]*.md")):
    for ln,line in enumerate(open(f,encoding="utf-8"),1):
        for m in re.finditer(r'"([^"]{80,})"',line):
            q=m.group(1); n=len(re.findall(r'[.!?…。！？](\s|$)',q))
            if n>=3 or len(q.split())>45: print(f[-30:],ln,n,len(q.split()),q[:150])
print("done")
