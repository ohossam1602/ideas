import json,re
B='/home/user/gmwork/games/088-sons-of-the-forest/'
d={}
for l in open(B+'_work/reviews/raw.jsonl',encoding='utf8'):
    r=json.loads(l)
    if r.get('n'): d[r['n']]=r
for i,l in enumerate(open(B+'02-content.md',encoding='utf8'),1):
    if '1.0+ 20' in l or 'EA 20' in l:
        rs=sorted({x for x in re.findall(r'\b[NP]\d{1,4}\b',l) if x in d})
        ds={x:d[x]['date'][:7] for x in rs}
        for m in re.findall(r'(1\.0\+|EA) (20\d\d-\d\d)( \(News[^)]*\))?',l):
            kind,mon,news=m
            ok = mon in ds.values() or bool(news) or ('News '+mon) in l
            mx=max(ds.values()) if ds else ''
            if not ok or (kind=='1.0+' and mx>mon and not news):
                print(i,kind,mon,news,'| max',mx,ds,'|',l[:110].strip())
