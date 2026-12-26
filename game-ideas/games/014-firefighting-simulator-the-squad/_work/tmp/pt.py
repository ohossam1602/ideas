import json,re
rows=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
rows=[r for r in rows if r.get('n')]
m=re.compile(r'\bpath\b|paths of|trajectory|numbers? (on|over|above) (the )?(fire|flame)|show(s)? numbers|путь напарник|маршрут напарник|路线|路徑',re.I)
for r in rows:
    x=m.search(r['text'])
    if x:
        t=r['text']; a=max(0,x.start()-60); print(r['n'], re.sub(r'\s+',' ',t[a:x.end()+60]))
