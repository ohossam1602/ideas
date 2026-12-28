import json,re,glob,sys
lo,hi=int(sys.argv[1]),int(sys.argv[2]); files=sys.argv[3:]
rows={}
for l in open('/home/user/gmwork/games/095-return-of-the-obra-dinn/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); rows[r['n']]=re.sub(r'\s+',' ',r['text'])
from collections import OrderedDict
d=OrderedDict()
for f in sorted(glob.glob('/home/user/gmwork/games/095-return-of-the-obra-dinn/[01]*.md')):
    b=f.split('/')[-1][:2]
    if files and b not in files: continue
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'\b([NP]\d+)\b',l):
            k=m.group(1)
            if k in rows and lo<=len(rows[k])<hi:
                if l.startswith('|'): ctx=l.strip()[:230]
                else: ctx=l[max(0,m.start()-130):m.end()+40].strip()
                d.setdefault(k,[]).append(f'{b}:{i} {ctx}')
print(len(d))
for k,v in d.items():
    seen=[]
    for x in v:
        if x not in seen: seen.append(x)
    print('##',k,'|| '.join(seen[:3])); print('   >',rows[k])
