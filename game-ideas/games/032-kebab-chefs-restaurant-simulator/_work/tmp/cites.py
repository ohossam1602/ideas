import re, json, random, sys, glob
rows={}
for l in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    if l.strip():
        r=json.loads(l); rows[r['n']]=r
cites=[]
for f in sorted(glob.glob('0*.md')+glob.glob('1*.md')):
    for i,line in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'\b([NP]\d{1,4})\b', line):
            if m.group(1) in rows:
                cites.append((f,i,m.group(1),line.strip()))
random.seed(int(sys.argv[1])); random.shuffle(cites)
print(len(cites),'citations')
seen=set(); n=0
for f,i,k,line in cites:
    if k in seen: continue
    seen.add(k); n+=1
    r=rows[k]
    j=line.find(k); start=max(0,j-230); 
    print('---',f,i,k)
    print('CLAIM:', line[start:j+60])
    print('REVIEW:', r['date'], r['language'], r['text'][:700].replace('\n',' '))
    if n>=int(sys.argv[2]): break
