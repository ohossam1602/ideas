import re,glob,os,sys
sys.stdout.reconfigure(encoding='utf-8')
for f in sorted(glob.glob('D:/Omar Games/games/028-animal-shelter-simulator/*.md')):
    for i,line in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'"([^"]{20,})"',line):
            q=m.group(1)
            parts=[p for p in re.split(r'(?<=[.!?])\s+(?=[A-ZÀ-Þ0-9"])',q) if p.strip()]
            if len(parts)>2: print(os.path.basename(f)[:2],i,len(parts),q[:220])
