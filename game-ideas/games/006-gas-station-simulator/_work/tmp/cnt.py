import json,re,sys
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
def txt(r): return ' '.join((r.get('text') or '').split())
neg=[r for r in R if r.get('kind')=='negative']; pos=[r for r in R if r.get('kind')=='positive']
eng_n=sum(1 for r in neg if r.get('language')=='english'); eng_p=sum(1 for r in pos if r.get('language')=='english')
print('reviews pos',len(pos),'english',eng_p,'neg',len(neg),'english',eng_n)
for a in sys.argv[1:]:
    name,rx=a.split('=',1)
    c=re.compile(rx,re.I)
    p=sum(1 for r in pos if c.search(txt(r))); n=sum(1 for r in neg if c.search(txt(r)))
    print(f'{name}: pos {p} neg {n}')
