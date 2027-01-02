# reviews of people who say where they stopped, with the hours played when writing
import re,sys,glob
base='/home/user/gmwork/games/046-bramble-the-mountain-king/_work/reviews/'
txt=''
for f in sorted(glob.glob(base+'negative-*.txt')+glob.glob(base+'positive-*.txt')): txt+=open(f,encoding='utf-8').read()+'\n'
items=re.split(r'\n(?=\[?[NP]\d+\b)',txt)
pat=re.compile(sys.argv[1],re.I); maxh=float(sys.argv[2]) if len(sys.argv)>2 else 99
n=0
for it in items:
    m=pat.search(it)
    if not m: continue
    h=re.search(r'([\d.]+) ?h',it[:120]); hh=float(h.group(1)) if h else -1
    if hh>maxh: continue
    n+=1
    a=max(0,m.start()-130); print(it[:60].replace('\n',' '),'|',it[a:m.end()+170].replace('\n',' '))
print(n)
