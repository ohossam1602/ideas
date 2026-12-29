import json,re,glob,sys
B='/home/claude/gmwork/games/087-the-forest/'
R={}
for l in open(B+'_work/reviews/raw.jsonl'):
    r=json.loads(l); R[r['n']]=r
C={}
for f in sorted(glob.glob(B+'[01]*.md')):
    for line in open(f):
        for m in re.finditer(r'\b[NP]\d+\b',line):
            a=line[:m.start()]; 
            s=max(a.rfind('. '),a.rfind('; '),a.rfind('| ')) ; ctx=a[max(0,m.start()-150):]
            C.setdefault(m.group(),[]).append((f.split('/')[-1][:2],re.sub(r'\s+',' ',ctx)))
lo,hi=int(sys.argv[1]),int(sys.argv[2])
sel=[n for n in C if lo<=len(R[n]['text'])<hi]
sel.sort(key=lambda n:(n[0],int(n[1:])))
if len(sys.argv)>3 and sys.argv[3]=='count': print(len(C),len(sel),sum(len(R[n]['text']) for n in sel)); sys.exit()
a,b=int(sys.argv[3]),int(sys.argv[4])
for n in sel[a:b]:
    print('##',n,re.sub(r'\s+',' ',R[n]['text']))
    seen=set()
    for f,c in C[n]:
        c=c[-110:]
        if c in seen: continue
        seen.add(c); print('    >',f,c)
