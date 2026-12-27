import re,sys,glob
pat=re.compile(sys.argv[1],re.I); pre=sys.argv[2]; mx=int(sys.argv[3])
n=0
for f in sorted(glob.glob('full-*.txt')):
    for l in open(f,encoding='utf8'):
        m0=re.match(r'\[([NP]\d+) [\d-]+ [\d.]+h (\w+)',l)
        if not m0 or m0.group(2)!='en' or m0.group(1)[0]!=pre: continue
        for s in re.split(r'(?<=[.!?])\s+',l.split(']',1)[1]):
            if pat.search(s) and 25<len(s)<230:
                print(m0.group(1),'|',s.strip()); n+=1; break
        if n>=mx: sys.exit()
