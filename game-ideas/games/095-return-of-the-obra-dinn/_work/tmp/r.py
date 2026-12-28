import re,sys,glob
txt=''
for f in sorted(glob.glob('full/*.txt')): txt+=open(f,encoding='utf-8').read()+'\n'
txt=re.sub(r'(?<!\n)\n(?!\[)','',txt)
d={}
for r in re.split(r'\n(?=\[[NP]\d+\|)',txt):
    m=re.match(r'\s*\[([NP]\d+)\|',r)
    if m: d[m.group(1)]=r.strip()
for k in sys.argv[1:]: print(d.get(k,k+' ?')); print()
