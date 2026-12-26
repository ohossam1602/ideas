import re,glob,os
for f in sorted(glob.glob("D:/Omar Games/games/054-granny/[01]*.md")):
    for ln,line in enumerate(open(f,encoding="utf-8"),1):
        for q in re.findall(r'"([^"]{20,})"',line):
            s=[x for x in re.split(r'(?<=[.!?])\s+',q.strip()) if x]
            if len(s)>2: print(os.path.basename(f),ln,len(s),q[:240])
