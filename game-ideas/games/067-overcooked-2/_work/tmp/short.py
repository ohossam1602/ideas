import re,glob,sys
side=sys.argv[1]; pat=re.compile(sys.argv[2],re.I); lim=int(sys.argv[3]); mx=int(sys.argv[4]) if len(sys.argv)>4 else 260
D={}
for f in sorted(glob.glob('/home/user/gmwork/games/067-overcooked-2/_work/tmp/full-*.txt')):
    t=open(f,encoding='utf8',errors='replace').read()
    ms=list(re.finditer(r'(?m)^\[([NP]\d{1,3}) ',t))
    for i,m in enumerate(ms):
        D[m.group(1)]=t[m.start():ms[i+1].start() if i+1<len(ms) else len(t)]
n=0
for k,v in D.items():
    if k[0]!=side: continue
    h=v.split(']',1)
    if ' en' not in h[0]: continue
    for s in re.split(r'(?<=[.!?])\s+',h[1].replace('\n',' ')):
        if pat.search(s) and 25<len(s)<mx:
            print(k,'|',s.strip()); n+=1
            if n>=lim: sys.exit()
