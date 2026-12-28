import json,re,glob
raw={}
for l in open('reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l); raw[d['n']]=d
k=[x for x in d if x not in('n',)]
print(k)
tot=0
for kind in('negative','positive'):
    out=[]
    for f in sorted(glob.glob(f'reviews/{kind}-0*.txt')):
        for l in open(f,encoding='utf8'):
            m=re.match(r'\[([NP]\d+) .*?\] (.*?) \[\+(\d+) characters\]\s*$',l)
            if m:
                n=m.group(1); r=int(m.group(3))
                t=re.sub(r'\s+',' ',raw[n].get('text') or raw[n].get('review') or '')
                out.append((n,r,t[-(r+30):]))
    s='\n'.join(f'[{n}] …{t}' for n,r,t in out)
    # split by 52k bytes
    parts=[];cur='';
    for line in s.split('\n'):
        if len((cur+line).encode())>54000 and cur: parts.append(cur);cur=''
        cur+=line+'\n'
    parts.append(cur)
    for i,p in enumerate(parts,1): open(f'tmp/tails-{kind[:3]}-{i:02d}.txt','w',encoding='utf8').write(p)
    print(kind,len(out),len(s.encode()),len(parts))
