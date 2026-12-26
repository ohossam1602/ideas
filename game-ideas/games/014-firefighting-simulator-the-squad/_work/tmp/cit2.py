import re,glob,os,json,collections
B='D:/Omar Games/games/014-firefighting-simulator-the-squad/'
rows={r['n']:r for r in (json.loads(l) for l in open(B+'_work/reviews/raw.jsonl',encoding='utf-8'))}
c=collections.OrderedDict()
for f in sorted(glob.glob(B+'*.md')):
    for i,line in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'\b([NP]\d{1,4})\b',line):
            c.setdefault(m.group(1),[]).append((os.path.basename(f)[:2],i))
ln=sorted(len(rows[k]['text']) for k in c if k in rows)
print(len(c),'cited;',sum(map(len,c.values())),'places; missing:',[k for k in c if k not in rows])
print('total chars',sum(ln),'; <=300:',sum(x<=300 for x in ln),'; <=800:',sum(x<=800 for x in ln),'; >2000:',sum(x>2000 for x in ln),'; capped at 500:',sum(min(x,500) for x in ln))
json.dump(c,open('cited.json','w'))
