import io,re,json,glob,collections
rv={}
for l in io.open('_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); rv[d['n']]=d
seen=collections.defaultdict(list)
for f in sorted(glob.glob('[01]*.md'))+['images/index.md']:
    for i,line in enumerate(io.open(f,encoding='utf-8'),1):
        for m in re.finditer(r'\(([^()]*?\b[NP]\d{1,4}\b[^()]*)\)',line):
            before=line[max(0,m.start()-160):m.start()].rstrip()
            if before.endswith(('"','."')): continue
            for n in re.findall(r'\b([NP]\d{1,4})\b',m.group(1)):
                if n in rv and rv[n]['language']=='english': seen[n].append((f[:2],before[-120:]))
print(len(seen),' '.join(sorted(seen,key=lambda x:(x[0],int(x[1:])))))

facts={'00','01','02','03','04','05','06','07'}
for n in sorted(seen,key=lambda x:(x[0],int(x[1:]))):
    use=[(f,c) for f,c in seen[n] if f in facts]
    if not use: continue
    t=' '.join(rv[n]['text'].split())
    print(n,'>>',t[:230]+('...' if len(t)>230 else ''),' USED %s: %s'%(use[0][0],use[0][1][-90:]))
