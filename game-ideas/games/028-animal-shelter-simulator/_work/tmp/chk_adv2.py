import re,json,sys,glob
sys.stdout.reconfigure(encoding='utf-8')
rv=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
pat=re.compile(r'(four|4|five|5|more) (people|applicants|applications|offers|answers|candidates|adopters|requests)|(only )?(two|2) (people|applicants|applications|offers|answers|candidates|adopters|requests)|double[d]? (the )?(number|amount)? ?(of )?(people|applicants|applications|offers|answers|candidates|adopters)',re.I)
for d in rv:
    for fld in ['text','developer_answer']:
        t=d.get(fld) or ''
        m=pat.search(t)
        if m: print(d['n'],d['date'],fld[:3],'|',t[max(0,m.start()-90):m.end()+90].replace('\n',' '))
print('--- news')
for i,l in enumerate(open('steam/news.md',encoding='utf-8'),1):
    if pat.search(l): print(i,l.strip()[:200])
