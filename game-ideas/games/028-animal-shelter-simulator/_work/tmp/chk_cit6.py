import re,json,sys
sys.stdout.reconfigure(encoding='utf-8')
rv={}
for l in open('D:/Omar Games/games/028-animal-shelter-simulator/_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); rv[d['n']]=d
for n,p in [('N489',r'Boo'),('N364',r'breath|pupp'),('N483',r'9|nine'),('P697',r'worst mini'),('N218',r'nintendogs'),('P550',r'nintendogs'),('P788',r'nintendogs'),('P554',r'x')]:
    if n not in rv: continue
    t=rv[n]['text']
    ms=list(re.finditer(p,t,re.I))[:2]
    print('==',n,rv[n]['language'],len(t))
    for m in ms: print('  ..',t[max(0,m.start()-140):m.end()+140].replace('\n',' '))
