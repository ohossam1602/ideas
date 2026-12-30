import json,sys,re
rows=[json.loads(l) for l in open(sys.argv[1],encoding='utf-8')]
print(rows[0].keys(), len(rows))
import glob
cut={}
for f in sorted(glob.glob(sys.argv[2]+'/*-0*.txt')):
    for line in open(f,encoding='utf-8'):
        m=re.match(r'\[([NP]\d+) \|',line)
        c=re.search(r'\[\+(\d+) characters\]\s*$',line)
        if m and c: cut[m.group(1)]=int(c.group(1))
print(len(cut),sum(cut.values()))
print(sum(v for k,v in cut.items() if k[0]=='N'))
