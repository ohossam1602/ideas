import json,re
r={json.loads(l)['n']:json.loads(l) for l in open('reviews/raw.jsonl')}
import glob
tot=0;items=[]
for f in sorted(glob.glob('reviews/negative-*.txt'))+sorted(glob.glob('reviews/positive-*.txt')):
    for l in open(f):
        m=re.match(r'\[([NP]\d+) \|',l)
        if not m: continue
        c=re.search(r'\[\+(\d+) characters\]\s*$',l)
        if c:
            k=int(c.group(1)); t=re.sub(r'\s+',' ',r[m.group(1)]['text']); items.append((m.group(1),k,r[m.group(1)]['language'],t[-k:] if k<len(t) else t,len(t)))
import collections
print(len(items),sum(i[1] for i in items))
b=collections.Counter()
for i in items: b[i[2]]+=i[1]
print(b.most_common(12))
print(sum(i[1] for i in items if i[0][0]=='N'), sum(i[1] for i in items if i[0][0]=='P'))
s=sorted(items,key=lambda x:-x[1]); print([(i[0],i[1],i[2]) for i in s[:80]])
skip={'N352','P520','P442','N169','P608','P726','P867'}
def tmpl(t): return len(re.findall(r'☑|✅|❌|🔳|☐|\( ?\)|\[ ?\]|✔',t))>9
def dump(kind,fn,cap):
    out='';n=0;k=0;dropped=[]
    for i in items:
        if i[0][0]!=kind: continue
        if i[0] in skip or tmpl(i[3]): dropped.append(i[0]); continue
        if i[1]<90: dropped.append(i[0]); continue
        e=f'[{i[0]}] …{i[3]}\n'
        if len(out)+len(e)>cap: n+=1; open(f'tmp/{fn}-{n:02d}.txt','w').write(out); out=''
        out+=e;k+=1
    n+=1; open(f'tmp/{fn}-{n:02d}.txt','w').write(out)
    print(kind,k,'in',n,'dropped',len(dropped),dropped)
dump('N','restN',75000); dump('P','restP',75000)
