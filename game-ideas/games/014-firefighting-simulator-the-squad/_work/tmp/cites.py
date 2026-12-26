import re,glob,os,json,collections
B='D:/Omar Games/games/014-firefighting-simulator-the-squad/'
R=B+'_work/reviews/raw.jsonl'
rows={}
for l in open(R,encoding='utf-8'):
    r=json.loads(l); rows[r['n']]=r
c=collections.OrderedDict()
for f in sorted(glob.glob(B+'*.md')):
    for i,line in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'\b([NP]\d{1,3})\b',line):
            c.setdefault(m.group(1),[]).append((os.path.basename(f)[:2],i))
print(len(c),'different reviews cited;', sum(len(v) for v in c.values()),'places')
tot=0
for k in c:
    t=rows.get(k)
    if not t: print('MISSING',k,c[k]); continue
    tot+=len(t['text'])
print('chars of text',tot)
long=[(k,len(rows[k]['text'])) for k in c if k in rows and len(rows[k]['text'])>1500]
print(len(long),'long ones')
