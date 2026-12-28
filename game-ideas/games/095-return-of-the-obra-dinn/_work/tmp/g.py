import re,sys,glob
pat=re.compile(sys.argv[1], re.I if len(sys.argv)<4 or sys.argv[3]!='c' else 0)
w=int(sys.argv[2]) if len(sys.argv)>2 else 60
mx=int(sys.argv[4]) if len(sys.argv)>4 else 40
txt=''
for f in sorted(glob.glob('full/*.txt')): txt+=open(f,encoding='utf-8').read()+'\n'
txt=re.sub(r'(?<!\n)\n(?!\[)','',txt)
n=0;ids=[]
for r in re.split(r'\n(?=\[[NP]\d+\|)',txt):
    m=re.match(r'\s*\[([NP]\d+)\|([^\]]*)\]',r)
    if not m: continue
    hits=list(pat.finditer(r,m.end()))
    if hits:
        n+=1; ids.append(m.group(1))
        if n<=mx and w>0:
            h=hits[0]; print(m.group(1),m.group(2).split('|')[2] if m.group(2).count('|')>1 else '',len(hits),':',r[max(m.end(),h.start()-w):h.end()+w].replace('\n',' '))
print('TOTAL',n,'N',sum(i[0]=='N' for i in ids),'P',sum(i[0]=='P' for i in ids))
if w==0: print(' '.join(ids[:120]))
