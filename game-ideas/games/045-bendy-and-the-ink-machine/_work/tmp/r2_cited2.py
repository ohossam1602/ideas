import json,re,glob
def norm(s): return re.sub(r'[^a-z0-9]+',' ',s.lower()).strip()
R={}
for l in open('../reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l); R[d['n']]=d
open_=[];ok=0;bad=[]
for f in sorted(glob.glob('../../[01]*.md')):
    fn=f.split('/')[-1][:2]
    for i,l in enumerate(open(f,encoding='utf8'),1):
        for m in re.finditer(r'\b([NP]\d{1,4})\b',l):
            k=m.group(1); t=norm(R[k]['text']); 
            qs=re.findall(r'["“]([^"“”]{6,}?)["”]',l)
            near=[q for q in qs if 0<=m.start()-l.find(q)-len(q)<60]
            hit=any(norm(x) in t for q in near for x in re.split(r'\.\.\.|…',q) if len(norm(x))>5)
            if hit: ok+=1
            else: open_.append((k,fn,i,l[max(0,m.start()-190):m.start()+40].strip()))
print('quote verified in that review',ok,'open',len(open_), len({o[0] for o in open_}))
d={}
for k,a,b,c in open_: d.setdefault(k,[]).append((a,b,c))
out=open('r2_open.txt','w'); n=0
for k in sorted(d,key=lambda k:(k[0],int(k[1:]))):
    r=R[k]; n+=len(r['text'])
    out.write(f"#### {k} {r['date']} {r['language']} {r['hours_then']}h v{r['helpful']} len{len(r['text'])}\n")
    for a,b,c in d[k]: out.write(f"  [{a}:{b}] {c}\n")
    out.write("  TEXT: "+re.sub(r'\s+',' ',r['text'])+"\n")
print(n)
