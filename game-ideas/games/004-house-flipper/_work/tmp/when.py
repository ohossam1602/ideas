import sys,re
sys.stdout.reconfigure(encoding='utf-8')
lines=open(sys.argv[1],encoding='utf-8').read().split('\n')
pat=re.compile(sys.argv[2],re.I)
w=int(sys.argv[3]) if len(sys.argv)>3 else 200
d='?'
for i,l in enumerate(lines,1):
    m=re.match(r'### (\d{4}-\d\d-\d\d)\s+(.*)',l)
    if m: d=m.group(1); t=m.group(2)[:60]
    for x in pat.finditer(l):
        s=max(0,x.start()-w//2); e=min(len(l),x.end()+w//2)
        if d!='?': print(f"{d} L{i} [{t}] ...{l[s:e]}")
        break
