import re,glob
B='/home/user/gmwork/games/095-return-of-the-obra-dinn/'
txt=''
for f in sorted(glob.glob(B+'_work/tmp/full/*.txt')): txt+=open(f,encoding='utf-8').read()+'\n'
txt=re.sub(r'(?<!\n)\n(?!\[)','',txt);d={}
for r in re.split(r'\n(?=\[[NP]\d+\|)',txt):
    m=re.match(r'\s*\[([NP]\d+)\|[^\]]*\]',r)
    if m: d[m.group(1)]=r[m.end():].strip().replace('\n',' ')
use={}
for f in sorted(glob.glob(B+'[01]*.md')):
    for l in open(f,encoding='utf-8'):
        for m in re.finditer(r'\b([NP]\d{1,3})\b',l):
            use.setdefault(m.group(1),[]).append((f.split('/')[-1][:2],l[max(0,m.start()-75):m.start()].replace('\n',' ')))
print(len(use),[k for k in use if k not in d])
for k in sorted(use,key=lambda x:(x[0],int(x[1:]))):
    if k in d and len(d[k])<=330:
        print(k,'##',d[k][:330]);
        for a,b in use[k][:4]: print('    ',a,b)
