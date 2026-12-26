import re,glob,io,sys
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
for f in sorted(glob.glob('D:/Omar Games/games/013-bakery-simulator/*.md'))+['D:/Omar Games/games/013-bakery-simulator/images/index.md']:
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        for q in re.findall(r'"([^"]+)"|“([^”]+)”|「([^」]+)」',l):
            s=next(x for x in q if x)
            parts=[p for p in re.split(r'(?<=[.!?。！？])\s+|(?<=[。！？])',s.strip()) if re.search(r'\w',p)]
            if len(parts)>=3: print(f.split('/')[-1],i,len(parts),s[:300])
