import re,sys,glob
# usage: c.py WIDTH MAXHITS REGEX [ids...]  (no ids = all reviews)
w=int(sys.argv[1]);mx=int(sys.argv[2]);pat=re.compile(sys.argv[3],re.I|re.S);ids=sys.argv[4:]
txt=''
base='/home/user/gmwork/games/095-return-of-the-obra-dinn/_work/tmp/full/*.txt'
for f in sorted(glob.glob(base)): txt+=open(f,encoding='utf-8').read()+'\n'
txt=re.sub(r'(?<!\n)\n(?!\[)','',txt)
d={}
for r in re.split(r'\n(?=\[[NP]\d+\|)',txt):
    m=re.match(r'\s*\[([NP]\d+)\|',r)
    if m: d[m.group(1)]=r.strip().replace('\n',' ')
n=0
keys=ids or sorted(d,key=lambda k:(k[0],int(k[1:])))
hits=[k for k in keys if k in d and pat.search(d[k])]
print('reviews with hit:',len(hits),'N',sum(k[0]=='N' for k in hits),'P',sum(k[0]=='P' for k in hits))
for k in hits:
    last=-1
    c=0
    for m in pat.finditer(d[k]):
        if m.start()<last: continue
        s=max(0,m.start()-w);e=min(len(d[k]),m.end()+w);last=e
        print(k,'…',d[k][s:e]);c+=1;n+=1
        if c>=4: break
    if n>=mx: print('... cut');break
